# -*- coding: utf-8 -*-
import json
import logging
import os
import traceback
from pathlib import Path
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Form, UploadFile, File, Request
from pydantic import BaseModel
from ..deps import lm, OUTPUT_DIR, fetch_ortofoto, fetch_vagar
from ..paths import proj_slug, run_dir
from ..api.lantmateriet import _to_poly
from .. import cache_fastighet as _cf
import concurrent.futures as _cfut
import threading as _threading
from ..utils import wgs84_to_sweref
from ..generators import generate_situationsplan
from ..generators.situationsplan import generate_situationsplan_pdf as _gen_splan_pdf
from ..generators.situationsplan import kartram_bounds as _kartram_bounds
from ..generators.kontrollplan_eldstad import generate_kontrollplan_eldstad
from ..generators.kontrollplan import generate_fullmakt
from ..generators.planritning_inomhus import generate_planritning_inomhus
from ..generators.planritning_inomhus import generate_planritning_inomhus_pdf as _gen_plan_pdf
from ..generators.etjanst_underlag import generate_etjanst_underlag
from ..actions.resolver import resolve_legal_type
from ..rules.produktdata import validate_produktdata, normalize_verkningsgrad_strict, TUNG_ELDSTAD_KG, GRANNHUS_TILLUFT_M, tung_eldstad_for
from ..rules.byggnadstyp import andamal_till_byggnadstyp
from ..rules.uppladdning import validera_uppladdning, UppladdningFel
from ..rules.dop_val import valj_basta_dop, kort_standard, extrahera_dop_datum, bygg_dop_meta
from .fastighet import berakna_narmaste_bostad_m
from ..rules.kommunkrav import krav_for as _krav_for
from ..rules.bilagor import bygg_bilagor as _bygg_bilagor
from ..db import query as _db_query, DatabaseUnavailable, READ_TIMEOUT
from .. import storage as _storage
from ..config import STARTKLART_FIRMA, STARTKLART_ORGNR, OMBUDSMODELL, KOMMUNNAMN as _KNAMN
from ..config import PILOTKOMMUNER as _PILOTKOMMUNER, PILOTKOMMUNER_TEXT as _PILOT_TEXT
from ..config import KARTBAKGRUND as _KARTBAKGRUND
from ..generators.kundguide import generate_kundguide as _gen_kundguide
from ..utils.beteckning import full_beteckning as _full_beteckning
from shapely.geometry import Point as _Pt

router = APIRouter(prefix='/api', tags=['eldstad'])
_log = logging.getLogger(__name__)


def _bet(trakt, block, enhet):
    return (trakt or '').strip().upper() + ' ' + str(block or '') + ':' + str(enhet or '')


def _try(fn):
    try:
        return fn()
    except Exception:
        return None


def _hamta_fastighet_c(kommun_kod, trakt, block, enhet):
    k = _cf.nyckel_fastighet(kommun_kod, _bet(trakt, block, enhet), 'fastighet')
    c = _cf.hamta(k)
    if c is not None:
        return c
    fi = lm.download_fastighetsindelning(kommun_kod)
    fast = lm.find_fastighet_by_beteckning(fi, trakt, block, enhet)
    if fast is not None:
        _cf.satt(k, fast)
    return fast


def _near_c(kommun_kod, bet, bounds):
    k = _cf.nyckel_fastighet(kommun_kod, bet, 'byggnader_near')
    c = _cf.hamta(k)
    if c is not None:
        return c
    bp = _try(lambda: lm.download_byggnader(kommun_kod))
    if bp is None:
        return []
    r = _try(lambda: lm.find_byggnader_near(bp, bounds))
    if r:
        _cf.satt(k, r)
    return r or []


def _within_c(kommun_kod, bet, geom):
    k = _cf.nyckel_fastighet(kommun_kod, bet, 'byggnader_within')
    c = _cf.hamta(k)
    if c is not None:
        return c
    bp = _try(lambda: lm.download_byggnader(kommun_kod))
    if bp is None:
        return []
    r = _try(lambda: lm.find_byggnader_within(bp, geom))
    if r:
        _cf.satt(k, r)
    return r or []


def _granspunkter_c(kommun_kod, bet, bounds):
    k = _cf.nyckel_fastighet(kommun_kod, bet, 'granspunkter')
    c = _cf.hamta(k)
    if c is not None:
        return c
    fi = _try(lambda: lm.download_fastighetsindelning(kommun_kod))
    r = _try(lambda: lm.find_granspunkter(fi, bounds)) if fi else []
    if r:
        _cf.satt(k, r)
    return r or []


def _ortofoto_c(kommun_kod, bounds):
    k = _cf.nyckel_bbox(kommun_kod, bounds, 'ortofoto')
    c = _cf.hamta(k)
    if c is not None:
        return c
    img, trans, exp = fetch_ortofoto(bounds, expand=0)
    if img is not None:
        _cf.satt(k, (img, trans, exp))
        return (img, trans, exp)
    return (None, None, None)


def _hamta_sidor_parallellt(kommun_kod, trakt, block, enhet, fastighet, ortofoto_bounds):
    bet = _bet(trakt, block, enhet)
    geom = fastighet['geometry']
    bounds = fastighet['bounds']
    with _cfut.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {
            'byggnader_near': ex.submit(_near_c, kommun_kod, bet, bounds),
            'byggnader_within': ex.submit(_within_c, kommun_kod, bet, geom),
            'granspunkter': ex.submit(_granspunkter_c, kommun_kod, bet, bounds),
            'vagar': ex.submit(_try, lambda: fetch_vagar(kommun_kod, bounds)),
        }
        if _KARTBAKGRUND == 'flygbild':
            futs['ortofoto'] = ex.submit(_ortofoto_c, kommun_kod, ortofoto_bounds)
        resultat = {n: f.result() for n, f in futs.items()}
    if 'ortofoto' not in resultat:
        resultat['ortofoto'] = (None, None, None)
    return resultat


def _strip_exif(raw):
    """Remove EXIF (incl. GPS) from image bytes; returns clean JPEG bytes."""
    try:
        from PIL import Image
        import io
        img = Image.open(io.BytesIO(raw))
        out = io.BytesIO()
        img.save(out, format='JPEG', quality=85)
        return out.getvalue()
    except Exception:
        return raw


def _bild_till_pdf_bytes(raw):
    from PIL import Image, ImageOps
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfgen import canvas
    import io
    img = Image.open(io.BytesIO(raw))
    img = ImageOps.exif_transpose(img).convert('RGB')
    w, h = img.size
    if max(w, h) > 2000:
        s = 2000.0 / max(w, h)
        img = img.resize((int(w * s), int(h * s)), Image.LANCZOS)
    jbuf = io.BytesIO()
    img.save(jbuf, format='JPEG', quality=85)
    jbuf.seek(0)
    reader = ImageReader(jbuf)
    iw, ih = reader.getSize()
    pw, ph = A4
    margin = 10 * mm
    aw = pw - 2 * margin
    ah = ph - 2 * margin
    scale = min(aw / iw, ah / ih)
    dw = iw * scale
    dh = ih * scale
    x = (pw - dw) / 2
    y = (ph - dh) / 2
    pbuf = io.BytesIO()
    c = canvas.Canvas(pbuf, pagesize=A4)
    c.drawImage(reader, x, y, dw, dh)
    c.save()
    return pbuf.getvalue()


def _plan_zip_entries(kundguide_path, dokument, krav):
    from startklart.rules.bilagor import _HANDLINGSNAMN

    entries = []
    if kundguide_path and os.path.exists(kundguide_path):
        entries.append((kundguide_path, 'kundguide.pdf'))

    falt_defs = krav.get('bilagor', {}).get('falt', []) if krav else []
    used_paths = {kundguide_path}
    counter = 1

    for fdef in falt_defs:
        lage = fdef.get('lage', 'kravs')
        if lage == 'ej_tillamplig':
            continue
        if lage == 'valfri' and fdef.get('belagg_typ') == 'internt':
            continue
        for key in fdef.get('dokument', []):
            val = dokument.get(key)
            if val is None:
                continue
            paths = [p for p in (val if isinstance(val, list) else [val])
                     if p and os.path.exists(p)]
            name = _HANDLINGSNAMN.get(key, key)
            flera = len(paths) > 1
            for idx, src in enumerate(paths, 1):
                if src in used_paths:
                    continue
                ext = os.path.splitext(src)[1] or '.pdf'
                suffix = ('_%d' % idx) if flera else ''
                arcname = '%d_%s%s%s' % (counter, name, suffix, ext)
                counter += 1
                entries.append((src, arcname))
                used_paths.add(src)

    if not falt_defs:
        for key, val in dokument.items():
            if key in ('handlingspaket', 'etjanst_underlag', 'kundguide'):
                continue
            paths = val if isinstance(val, list) else [val]
            name = _HANDLINGSNAMN.get(key, key)
            for src in paths:
                if not src or not os.path.exists(src):
                    continue
                if src in used_paths:
                    continue
                ext = os.path.splitext(src)[1] or '.pdf'
                arcname = '%d_%s%s' % (counter, name, ext)
                counter += 1
                entries.append((src, arcname))
                used_paths.add(src)

    return entries


def _bygg_zip(proj_dir, kundguide_path, dokument, krav,
              zip_name='nedladdning.zip'):
    """Create zip with named files based on bilage-field order."""
    from ..zip_handlingar import skriv_zip
    zip_path = os.path.join(proj_dir, zip_name)
    entries = _plan_zip_entries(kundguide_path, dokument, krav)
    return skriv_zip(zip_path, entries)

_TAKFORMER_WL = ('sadeltak', 'pulpettak', 'valmat', 'platt')


def _normalisera_tal(key, raw):
    if raw is None or raw == '':
        return None
    s = str(raw).replace(',', '.').strip()
    if s == '':
        return None
    try:
        return float(s)
    except (TypeError, ValueError):
        raise HTTPException(400, '%s m\u00e5ste vara ett tal' % key)


def _krav_heltal_block_enhet(block, enhet):
    for v in (block, enhet):
        s = str(v or '').strip()
        if s and not s.isdigit():
            raise HTTPException(422, 'Block och enhet ska vara heltal.')


def _validera_fasad_falt(takform, vagghojd_m, taklutning_grader, nockhojd_m,
                           skorsten_beskrivning,
                           befintlig_skorsten_hojd_over_tak_m=None):
    if takform not in _TAKFORMER_WL:
        raise HTTPException(400,
            'takform: ok\u00e4nd takform (sadeltak, pulpettak, valmat eller platt)')
    if vagghojd_m is None:
        raise HTTPException(400, 'vagghojd_m kr\u00e4vs')
    if not 2.0 <= float(vagghojd_m) <= 8.0:
        raise HTTPException(400, 'vagghojd_m: v\u00e4ggh\u00f6jd ska vara 2,0-8,0 m')
    if takform != 'platt' and taklutning_grader is None and nockhojd_m is None:
        raise HTTPException(400,
            'taklutning_grader eller nockhojd_m kr\u00e4vs')
    if taklutning_grader is not None:
        if not 0.0 <= float(taklutning_grader) <= 60.0:
            raise HTTPException(400, 'taklutning_grader: 0-60 grader')
        if takform == 'platt' and float(taklutning_grader) != 0.0:
            raise HTTPException(400,
                'taklutning_grader: platt tak kr\u00e4ver 0 grader')
    if nockhojd_m is not None:
        if float(nockhojd_m) > 15.0:
            raise HTTPException(400, 'nockhojd_m: h\u00f6gst 15 m')
        if takform != 'platt' and float(nockhojd_m) <= float(vagghojd_m):
            raise HTTPException(400,
                'nockhojd_m: m\u00e5ste vara st\u00f6rre \u00e4n v\u00e4ggh\u00f6jd')
    if befintlig_skorsten_hojd_over_tak_m is not None:
        if not 0.3 <= float(befintlig_skorsten_hojd_over_tak_m) <= 5.0:
            raise HTTPException(400,
                'befintlig_skorsten_hojd_over_tak_m: 0,3-5,0 m')
    if skorsten_beskrivning and len(skorsten_beskrivning) > 80:
        raise HTTPException(400,
            'skorsten_beskrivning: h\u00f6gst 80 tecken')


def _klampa_placement_till_inre(target_poly, placement_x, placement_y,
                                  eld_riktning_grad=None):
    from shapely.affinity import translate as _translate
    from startklart.rules.placering_zoner import (
        klampa_till_inre as _klampa,
        auto_riktning_grad as _auto_rikt,
    )
    _local_poly = _translate(
        target_poly, xoff=-target_poly.bounds[0],
        yoff=-target_poly.bounds[1])
    _rg = (float(eld_riktning_grad)
           if eld_riktning_grad is not None
           else _auto_rikt(_local_poly, placement_x, placement_y))
    _nx, _ny, _klampad = _klampa(_local_poly, placement_x, placement_y,
                                   riktning_grad=_rg)
    return _nx, _ny, _klampad


def _bygg_fasad_dict(target_poly, placement_x, placement_y, kommunnamn,
                      beteckning, rokkanal_typ, takform, vagghojd_m,
                      taklutning_grader, nockhojd_m,
                      skorsten_beskrivning,
                      befintlig_skorsten_hojd_over_tak_m=None,
                      skorsten_bredd_m=None,
                      genomforing_x=None, genomforing_y=None,
                      fasad_skala=None):
    from startklart.generators.fasad_geometri import (
        byggnad_matt as _bm, skorsten_lage as _sl,
        utanpaliggande_lage as _ul)
    _bl, _bb, _ = _bm(target_poly)
    _tpx = target_poly.bounds[0] + float(placement_x)
    _tpy = target_poly.bounds[1] + float(placement_y)
    _skorsten_pt = (_tpx, _tpy)
    _utanpa_nearest = None
    if rokkanal_typ == 'utanpaliggande':
        _skorsten_pt, _utanpa_nearest, (_sxm, _sym) = _ul(
            target_poly, (_tpx, _tpy))
    else:
        _sxm, _sym = _sl(target_poly, (_tpx, _tpy))
        _sxm = max(0.0, min(_bl, _sxm))
        _sym = max(0.0, min(_bb, _sym))
    _poly_pts = list(target_poly.exterior.coords)[:-1]
    _gxm = None
    _gym = None
    _amatt_m = 0.0
    _genomforing_pt = None
    if (rokkanal_typ != 'utanpaliggande'
            and genomforing_x is not None and genomforing_y is not None):
        _gpx = target_poly.bounds[0] + float(genomforing_x)
        _gpy = target_poly.bounds[1] + float(genomforing_y)
        _genomforing_pt = (_gpx, _gpy)
        _gxm, _gym = _sl(target_poly, (_gpx, _gpy))
        _gxm = max(0.0, min(_bl, _gxm))
        _gym = max(0.0, min(_bb, _gym))
        _amatt_m = round(((_gxm - _sxm) ** 2
                           + (_gym - _sym) ** 2) ** 0.5, 2)
    d = {
        'kommunnamn': kommunnamn, 'beteckning': beteckning,
        'langd_m': _bl, 'bredd_m': _bb, 'takform': takform,
        'vagghojd_m': float(vagghojd_m),
        'skorsten_x_m': _sxm, 'skorsten_y_m': _sym,
        'polygon': _poly_pts, 'skorsten_punkt': _skorsten_pt,
        'rokkanal_typ': rokkanal_typ,
        '_utanpa_nearest': _utanpa_nearest,
    }
    if _gxm is not None:
        d['genomforing_x_m'] = _gxm
        d['genomforing_y_m'] = _gym
        d['a_matt_m'] = _amatt_m
        d['genomforing_punkt'] = _genomforing_pt
    if taklutning_grader is not None:
        d['taklutning_grader'] = float(taklutning_grader)
    if nockhojd_m is not None:
        d['nockhojd_m'] = float(nockhojd_m)
    if skorsten_beskrivning:
        d['skorsten_beskrivning'] = skorsten_beskrivning
    if befintlig_skorsten_hojd_over_tak_m is not None:
        d['befintlig_skorsten_hojd_over_tak_m'] = float(
            befintlig_skorsten_hojd_over_tak_m)
    if skorsten_bredd_m is not None:
        d['skorsten_bredd_m'] = float(skorsten_bredd_m)
    if fasad_skala is not None:
        d['fasad_skala'] = int(fasad_skala)
    return d


_A_MATT_MAX_M = 6.0


def _parse_genomforing(target_poly, gx_raw, gy_raw, rokkanal_typ,
                       placement_x=None, placement_y=None):
    '''Parsar genomforing_x/y fran formularet och validerar lage.

    Returnerar (gx_lokal, gy_lokal) i polygonens lokala frame
    (minus bounds-origo), eller (None, None) om ej angivet eller om
    rokkanal_typ == utanpaliggande. HTTPException(400) vid fel.'''
    if rokkanal_typ == 'utanpaliggande':
        return None, None
    if gx_raw is None or gy_raw is None:
        return None, None
    _sx = str(gx_raw).strip()
    _sy = str(gy_raw).strip()
    if _sx == '' or _sy == '':
        return None, None
    try:
        gx = float(_sx.replace(',', '.'))
        gy = float(_sy.replace(',', '.'))
    except (ValueError, TypeError):
        raise HTTPException(400, 'genomforing_x/y: m\u00e5ste vara tal')
    from shapely.geometry import Point as _Pt
    _wx = target_poly.bounds[0] + gx
    _wy = target_poly.bounds[1] + gy
    if not target_poly.buffer(1e-9).contains(_Pt(_wx, _wy)):
        raise HTTPException(
            400, 'Genomf\u00f6ringen m\u00e5ste ligga inom byggnaden')
    if placement_x is not None and placement_y is not None:
        _dx = gx - float(placement_x)
        _dy = gy - float(placement_y)
        _L = (_dx * _dx + _dy * _dy) ** 0.5
        if _L > _A_MATT_MAX_M + 0.005:
            raise HTTPException(
                400, 'A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m')
    return gx, gy


_ELDSTAD_TYPER_WL = {
    'bastukamin', 'braskamin', 'kassett_i_befintlig_oppen_spis',
    'kalekugn', 'vedspis_koksspis', 'varmepanna', 'oppen_spis',
}
_ATGARD_WL = {'installation', 'vasentlig_andring'}
_BYGGNADSTYP_WL = {
    'enbostadshus', 'flerbostadshus', 'fritidshus',
    'tvabostadshus', 'annat',
}
_BARANDE_WL = {
    'betongplatta', 'betongbjalklag', 'trabjalklag',
    'befintlig_eldstadsplats', 'annat',
}
_BARANDE_ETIKETT = {
    'betongplatta': 'Betongplatta p\u00e5 mark',
    'betongbjalklag': 'Betongbj\u00e4lklag',
    'trabjalklag': 'Tr\u00e4bj\u00e4lklag',
    'befintlig_eldstadsplats': 'Befintligt eldstadsfundament/skorstensfot',
    'annat': None,
}
_FORBRANN_WL = {
    'rumsluft', 'direkt_uteluft', 'uteluftsdon', 'annat',
}
_FORBRANN_ETIKETT = {
    'rumsluft': 'Rumsluft (ingen separat tilluft)',
    'direkt_uteluft': 'Direkt uteluftsanslutning till eldstaden (kanal genom v\u00e4gg/golv)',
    'uteluftsdon': 'Uteluftsdon i rummet d\u00e4r eldstaden st\u00e5r',
    'annat': None,
}
_AUTO_NEJ_PREFIX = 'Nej \u2013 ingen bostadsbyggnad inom 10\u00a0m'


def _tilluft_auto_nej_tekst(avstand_m):
    return ('%s enligt Lantm\u00e4teriets byggnadsdata '
            '(ber\u00e4knat avst\u00e5nd %s\u00a0m)'
            % (_AUTO_NEJ_PREFIX, ('%.1f' % avstand_m).replace('.', ',')))


def _tilluft_narmaste_text(avstand_m):
    return ('N\u00e4rmaste bostadshus p\u00e5 annan fastighet ligger '
            'ca %d\u00a0m fr\u00e5n byggnaden.' % int(round(avstand_m)))


def _db_503():
    raise HTTPException(status_code=503,
                        detail='Databasen svarar inte \u2014 f\u00f6rs\u00f6k igen om n\u00e5gra sekunder')


def _storage_503():
    raise HTTPException(status_code=503,
                        detail='Lagring svarar inte \u2014 f\u00f6rs\u00f6k igen om n\u00e5gra sekunder')


def _falt_skalor(bilagekrav, falt_id):
    """Extract skalor list for a given falt id from bilagekrav."""
    for f in bilagekrav.get('falt', []):
        if f.get('id') == falt_id:
            return f.get('skalor') or None
    return None


_BYGGR_DIR = Path(__file__).parent.parent / 'data' / 'byggr'
_etjanst_mapp_cache = {}


def _etjanst_mapp(kommun_kod):
    if kommun_kod in _etjanst_mapp_cache:
        return _etjanst_mapp_cache[kommun_kod]
    p = _BYGGR_DIR / ('%s.json' % kommun_kod)
    mapp = {}
    if p.exists():
        try:
            mapp = json.loads(p.read_text(encoding='utf-8')).get('etjanst_falt', {})
        except Exception:
            pass
    _etjanst_mapp_cache[kommun_kod] = mapp
    return mapp


def _parse_innervagg_avstand_m(raw, ok_sidor):
    if not raw:
        return {}
    try:
        parsed = json.loads(raw)
    except Exception:
        raise HTTPException(
            400, 'Avst\u00e5nd till innerv\u00e4gg: ogiltigt format.')
    if not isinstance(parsed, dict):
        raise HTTPException(
            400, 'Avst\u00e5nd till innerv\u00e4gg: ogiltigt format.')
    ut = {}
    for sk, sv in parsed.items():
        if sk not in ok_sidor:
            raise HTTPException(
                400, 'Avst\u00e5nd till innerv\u00e4gg: ok\u00e4nd sida.')
        try:
            sf = float(sv)
        except (TypeError, ValueError):
            raise HTTPException(
                400, 'Avst\u00e5nd till innerv\u00e4gg: '
                     'v\u00e4rdet m\u00e5ste vara ett tal.')
        if sf < 0.05 - 1e-6 or sf > 0.95 + 1e-6:
            raise HTTPException(
                400, 'Avst\u00e5nd till innerv\u00e4gg: '
                     'v\u00e4rdet m\u00e5ste vara mellan 0,05 och 0,95 m.')
        ut[sk] = round(round(sf * 20.0) / 20.0, 2)
    return ut


def _em_entry(em, logisk, etikett_fallback, varde):
    m = em.get(logisk, {})
    entry = {'etikett': m.get('etikett', etikett_fallback), 'varde': varde}
    if m.get('falt_id'):
        entry['falt_id'] = m['falt_id']
    return entry


@router.post('/generate/eldstad')
def api_generate_eldstad(
    kommun_kod: str = Form(...),
    trakt: str = Form(...),
    block: str = Form(''),
    enhet: str = Form(...),
    in_detaljplan: str = Form('true'),
    eldstad_typ: str = Form(''),
    antal_vaningar: int = Form(1),
    eldstad_vaning: str = Form('bottenvaning'),
    rum_namn: str = Form(''),
    rum_overvaning: str = Form(''),
    eld_riktning_grad: Optional[float] = Form(None),
    innervagg_finns: Optional[str] = Form(None),
    innervagg_sidor: Optional[str] = Form(None),
    innervagg_brannbar: Optional[str] = Form(None),
    innervagg_avstand_m: Optional[str] = Form(None),
    ytterv_material: Optional[str] = Form(None),
    building_lat: Optional[float] = Form(None),
    building_lon: Optional[float] = Form(None),
    placement_x: Optional[float] = Form(None),
    placement_y: Optional[float] = Form(None),
    genomforing_x: Optional[str] = Form(None),
    genomforing_y: Optional[str] = Form(None),
    rokkanal_typ: Optional[str] = Form(None),
    rokkanal_fasad: Optional[int] = Form(None),
    rokkanal_position: float = Form(0.5),
    produkt_id: Optional[str] = Form(None),
    tillverkare: Optional[str] = Form(None),
    modell: Optional[str] = Form(None),
    typ: str = Form('braskamin'),
    effekt_kw: Optional[float] = Form(None),
    rokror_diameter_mm: Optional[int] = Form(None),
    rokgas_temp_c: Optional[int] = Form(None),
    verkningsgrad: Optional[float] = Form(None),
    vikt_kg: Optional[float] = Form(None),
    sk_tillverkare: Optional[str] = Form(None),
    sk_modell: Optional[str] = Form(None),
    sk_inner_diameter_mm: Optional[int] = Form(None),
    sk_ytter_diameter_mm: Optional[int] = Form(None),
    sk_max_rokgas_temp_c: Optional[int] = Form(None),
    sk_material: Optional[str] = Form(None),
    sk_ce_markt: Optional[str] = Form(None),
    sk_produkt_id: Optional[str] = Form(None),
    eldstad_typer: Optional[List[str]] = Form(default=None),
    atgard: Optional[str] = Form(None),
    byggnadstyp_etjanst: Optional[str] = Form(None),
    barande_konstruktion: Optional[str] = Form(None),
    barande_konstruktion_fritext: Optional[str] = Form(None),
    forbranningsluft_fritext: Optional[str] = Form(None),
    montor_firma: Optional[str] = Form(None),
    montor_orgnr: Optional[str] = Form(None),
    montor_namn: Optional[str] = Form(None),
    montor_telefon: Optional[str] = Form(None),
    montor_epost: Optional[str] = Form(None),
    forbranningsluft: Optional[str] = Form(None),
    dop_eldstad: Optional[UploadFile] = File(None),
    dop_skorsten: Optional[UploadFile] = File(None),
    fasadritning: Optional[List[UploadFile]] = File(default=None),
    konstruktionshandling: Optional[UploadFile] = File(None),
    foton: Optional[List[UploadFile]] = File(default=None),
    takform: Optional[str] = Form(None),
    vagghojd_m: Optional[str] = Form(None),
    taklutning_grader: Optional[str] = Form(None),
    nockhojd_m: Optional[str] = Form(None),
    skorsten_beskrivning: Optional[str] = Form(None),
    befintlig_skorsten_hojd_over_tak_m: Optional[str] = Form(None),
    skorsten_bredd_m: Optional[str] = Form(None),
    *,
    request: Request,
):
    from ..skydd import spar as _spar
    from ..skydd import tak as _tak
    _spar.logga(request, 'eldstad', kommun_kod)
    _pid = _spar.pilotkod_id(request)
    if _pid and _tak.rakna_generering(_pid):
        return _tak.svar_429('generering', _pid)
    _tok_kid = _spar.AKTUELLT_KOD_ID.set(_spar.kod_id(request))
    try:
        return _eldstad_body(
            kommun_kod, trakt, block, enhet, in_detaljplan, eldstad_typ,
            antal_vaningar, eldstad_vaning, rum_namn, rum_overvaning,
            eld_riktning_grad, innervagg_finns, innervagg_sidor,
            innervagg_brannbar, innervagg_avstand_m, ytterv_material,
            building_lat, building_lon, placement_x, placement_y,
            genomforing_x, genomforing_y, rokkanal_typ, rokkanal_fasad,
            rokkanal_position, produkt_id, tillverkare, modell, typ,
            effekt_kw, rokror_diameter_mm, rokgas_temp_c, verkningsgrad,
            vikt_kg, sk_tillverkare, sk_modell, sk_inner_diameter_mm,
            sk_ytter_diameter_mm, sk_max_rokgas_temp_c, sk_material,
            sk_ce_markt, sk_produkt_id, eldstad_typer, atgard,
            byggnadstyp_etjanst, barande_konstruktion,
            barande_konstruktion_fritext, forbranningsluft_fritext,
            montor_firma, montor_orgnr, montor_namn, montor_telefon,
            montor_epost, forbranningsluft, dop_eldstad, dop_skorsten,
            fasadritning, konstruktionshandling, foton, takform,
            vagghojd_m, taklutning_grader, nockhojd_m,
            skorsten_beskrivning, befintlig_skorsten_hojd_over_tak_m,
            skorsten_bredd_m, request)
    finally:
        _spar.AKTUELLT_KOD_ID.reset(_tok_kid)


def _eldstad_body(
    kommun_kod, trakt, block, enhet, in_detaljplan, eldstad_typ,
    antal_vaningar, eldstad_vaning, rum_namn, rum_overvaning,
    eld_riktning_grad, innervagg_finns, innervagg_sidor,
    innervagg_brannbar, innervagg_avstand_m, ytterv_material,
    building_lat, building_lon, placement_x, placement_y,
    genomforing_x, genomforing_y, rokkanal_typ, rokkanal_fasad,
    rokkanal_position, produkt_id, tillverkare, modell, typ,
    effekt_kw, rokror_diameter_mm, rokgas_temp_c, verkningsgrad,
    vikt_kg, sk_tillverkare, sk_modell, sk_inner_diameter_mm,
    sk_ytter_diameter_mm, sk_max_rokgas_temp_c, sk_material,
    sk_ce_markt, sk_produkt_id, eldstad_typer, atgard,
    byggnadstyp_etjanst, barande_konstruktion,
    barande_konstruktion_fritext, forbranningsluft_fritext,
    montor_firma, montor_orgnr, montor_namn, montor_telefon,
    montor_epost, forbranningsluft, dop_eldstad, dop_skorsten,
    fasadritning, konstruktionshandling, foton, takform,
    vagghojd_m, taklutning_grader, nockhojd_m,
    skorsten_beskrivning, befintlig_skorsten_hojd_over_tak_m,
    skorsten_bredd_m, request,
):
    if kommun_kod not in _PILOTKOMMUNER:
        raise HTTPException(422, _PILOT_TEXT)
    _krav_heltal_block_enhet(block, enhet)
    vagghojd_m = _normalisera_tal('vagghojd_m', vagghojd_m)
    taklutning_grader = _normalisera_tal('taklutning_grader', taklutning_grader)
    nockhojd_m = _normalisera_tal('nockhojd_m', nockhojd_m)
    befintlig_skorsten_hojd_over_tak_m = _normalisera_tal(
        'befintlig_skorsten_hojd_over_tak_m',
        befintlig_skorsten_hojd_over_tak_m)
    skorsten_bredd_m = _normalisera_tal('skorsten_bredd_m', skorsten_bredd_m)
    takform = takform or None
    skorsten_beskrivning = skorsten_beskrivning or None
    try:
        in_detaljplan_bool = in_detaljplan.lower() not in ('false', '0', 'no')
        sk_ce_markt_bool = None
        if sk_ce_markt is not None:
            sk_ce_markt_bool = sk_ce_markt.lower() not in ('false', '0', 'no')

        dop_eld_bytes = None
        _vgr_from_registry = False
        rokgas_temp_stos_c = None
        reg_en_standard = None

        dop_meta = None
        reg_for_meta = None

        if produkt_id:
            try:
                prod_rows = _db_query(
                    'SELECT id::text, varumarke, modell, en_standard, specs FROM produkt'
                    " WHERE id = %s AND typ = 'eldstad' AND status = 'verifierad'"
                    " AND NOT (specs ? 'dold')",
                    (produkt_id,),
                    timeout=READ_TIMEOUT,
                )
            except DatabaseUnavailable:
                _db_503()
            except Exception:
                _db_503()

            if not prod_rows:
                raise HTTPException(400, 'Produkt ej hittad eller ej verifierad i registret')

            klickad = prod_rows[0]
            try:
                syskon_rows = _db_query(
                    'SELECT id::text, varumarke, modell, en_standard, specs FROM produkt'
                    " WHERE varumarke = %s AND modell = %s AND typ = 'eldstad' AND status = 'verifierad'"
                    " AND NOT (specs ? 'dold')",
                    (klickad['varumarke'], klickad['modell']),
                    timeout=READ_TIMEOUT,
                )
            except DatabaseUnavailable:
                _db_503()
            except Exception:
                _db_503()

            reg = valj_basta_dop(syskon_rows) or klickad
            specs = reg['specs'] or {}
            tillverkare = reg['varumarke']
            modell = reg['modell']
            reg_en_standard = reg.get('en_standard')
            effektiv_produkt_id = reg['id']
            if effektiv_produkt_id != produkt_id:
                _log.info('produkt_id %s ersatt av %s (basta DoP for %s %s)',
                          produkt_id, effektiv_produkt_id, tillverkare, modell)
            produkt_id = effektiv_produkt_id
            dop_meta = bygg_dop_meta(reg)
            reg_for_meta = reg

            # Registry specs override form fields
            for falt, key in (('effekt_kw', 'effekt_kw'), ('verkningsgrad', 'verkningsgrad'),
                               ('rokgas_temp_c', 'rokgas_temp_c'), ('vikt_kg', 'vikt_kg')):
                val = specs.get(key)
                if val is not None:
                    _log.info('produkt_id=%s: %s fran registret (%s)', produkt_id, key, val)
                    if key == 'effekt_kw':
                        effekt_kw = float(val)
                    elif key == 'verkningsgrad':
                        verkningsgrad = float(val)
                        _vgr_from_registry = True
                    elif key == 'rokgas_temp_c':
                        rokgas_temp_c = int(val)
                    elif key == 'vikt_kg':
                        vikt_kg = float(val)

            stos_val = specs.get('rokgas_temp_stos_c')
            if stos_val is not None:
                rokgas_temp_stos_c = int(stos_val)

            reg_rokror = specs.get('rokror_diameter_mm')
            if reg_rokror is not None:
                _log.info('produkt_id=%s: rokror_diameter_mm fran registret (%s)', produkt_id, reg_rokror)
                rokror_diameter_mm = int(reg_rokror)
            elif rokror_diameter_mm is None and kommun_kod != '0188':
                raise HTTPException(400, 'rokror_diameter_mm saknas i registret och i formularet')

            # Fetch DoP from storage via dokument table
            try:
                dok_rows = _db_query(
                    "SELECT storage_key FROM dokument WHERE produkt_id = %s AND doktyp = 'dop' ORDER BY upplagd DESC LIMIT 1",
                    (produkt_id,),
                    timeout=READ_TIMEOUT,
                )
            except DatabaseUnavailable:
                _db_503()
            except Exception:
                _db_503()

            if dok_rows:
                storage_key = dok_rows[0]['storage_key']
                try:
                    dop_eld_bytes = _storage.get(storage_key)
                except Exception:
                    _log.error('Kunde inte hamta DoP fran storage: %s', storage_key)
                    _storage_503()
            else:
                _log.warning('produkt_id=%s: inget DoP-dokument hittat i registret', produkt_id)

        if not tillverkare or not modell:
            raise HTTPException(400, 'tillverkare och modell kravs nar produkt_id saknas')

        if dop_eld_bytes is None:
            if dop_eldstad is None:
                raise HTTPException(400, 'DoP eldstad kravs nar produkt_id saknas eller DoP saknas i registret')
            dop_eld_bytes = dop_eldstad.file.read()
            if len(dop_eld_bytes) > 10 * 1024 * 1024:
                raise HTTPException(400, 'DoP eldstad \u00f6verskrider 10 MB')
            try:
                validera_uppladdning(dop_eld_bytes, 'Prestandadeklaration eldstad', ['pdf'])
            except UppladdningFel as _e:
                raise HTTPException(400, str(_e))

        if reg_for_meta and dop_meta and not dop_meta.get('dop_datum') and dop_eld_bytes:
            dop_meta = bygg_dop_meta(reg_for_meta, dop_eld_bytes)

        if not _vgr_from_registry and verkningsgrad is not None:
            try:
                verkningsgrad = normalize_verkningsgrad_strict(verkningsgrad)
            except ValueError as e:
                raise HTTPException(400, str(e))

        if effekt_kw is None:
            raise HTTPException(400, 'effekt_kw kravs')
        if rokgas_temp_c is None:
            raise HTTPException(400, 'rokgas_temp_c kravs')
        if verkningsgrad is None:
            raise HTTPException(400, 'verkningsgrad kravs')

        prod_data = {
            'tillverkare': tillverkare,
            'modell': modell,
            'effekt_kw': effekt_kw,
            'rokror_diameter_mm': rokror_diameter_mm,
            'rokgas_temp_c': rokgas_temp_c,
            'rokgas_temp_stos_c': rokgas_temp_stos_c,
            'verkningsgrad': verkningsgrad,
            'vikt_kg': vikt_kg,
            'sk_tillverkare': sk_tillverkare,
            'sk_modell': sk_modell,
            'sk_inner_diameter_mm': sk_inner_diameter_mm,
            'sk_ytter_diameter_mm': sk_ytter_diameter_mm,
            'sk_max_rokgas_temp_c': sk_max_rokgas_temp_c,
            'sk_material': sk_material,
            'sk_ce_markt': sk_ce_markt_bool,
        }
        validation = validate_produktdata(prod_data)
        if validation['errors']:
            raise HTTPException(400, '; '.join(validation['errors']))

        dop_sk_bytes = None
        if rokkanal_typ != 'befintlig':
            if sk_produkt_id:
                try:
                    sk_prod_rows = _db_query(
                        'SELECT id::text, varumarke, tillverkare, modell, specs'
                        " FROM produkt"
                        " WHERE id = %s AND typ = 'skorsten' AND status = 'verifierad'"
                        " AND NOT (specs ? 'dold')",
                        (sk_produkt_id,),
                        timeout=READ_TIMEOUT,
                    )
                except DatabaseUnavailable:
                    _db_503()
                except Exception:
                    _db_503()
                if sk_prod_rows:
                    _sk_row = sk_prod_rows[0]
                    _sk_specs = _sk_row['specs'] or {}
                    if not sk_tillverkare:
                        sk_tillverkare = _sk_row['tillverkare']
                    if not sk_modell:
                        sk_modell = _sk_row['modell']
                    if sk_inner_diameter_mm is None and _sk_specs.get('rokror_diameter_mm') is not None:
                        sk_inner_diameter_mm = int(_sk_specs['rokror_diameter_mm'])
                    if (skorsten_bredd_m is None
                            and _sk_specs.get('yttermatt_bredd_m') is not None):
                        skorsten_bredd_m = float(_sk_specs['yttermatt_bredd_m'])
                    try:
                        sk_dok_rows = _db_query(
                            "SELECT storage_key FROM dokument WHERE produkt_id = %s AND doktyp = 'dop' ORDER BY upplagd DESC LIMIT 1",
                            (sk_produkt_id,),
                            timeout=READ_TIMEOUT,
                        )
                    except DatabaseUnavailable:
                        _db_503()
                    except Exception:
                        _db_503()
                    if sk_dok_rows:
                        try:
                            dop_sk_bytes = _storage.get(sk_dok_rows[0]['storage_key'])
                        except Exception:
                            _log.error('Kunde inte hamta skorsten-DoP fran storage: %s', sk_dok_rows[0]['storage_key'])
                            _storage_503()
                    else:
                        _log.warning('sk_produkt_id=%s: inget DoP-dokument hittat i registret', sk_produkt_id)
            if dop_sk_bytes is None and dop_skorsten is not None:
                dop_sk_bytes = dop_skorsten.file.read()
                if len(dop_sk_bytes) > 10 * 1024 * 1024:
                    raise HTTPException(400, 'DoP skorsten \u00f6verskrider 10 MB')
                try:
                    validera_uppladdning(dop_sk_bytes, 'Prestandadeklaration skorsten', ['pdf'])
                except UppladdningFel as _e:
                    raise HTTPException(400, str(_e))

        _fasad_entries = []
        if fasadritning:
            for f_upload in fasadritning:
                raw = f_upload.file.read()
                try:
                    ext = validera_uppladdning(
                        raw, 'Fasadritning', ['pdf', 'png', 'jpeg'])
                except UppladdningFel as _e:
                    raise HTTPException(400, str(_e))
                _fasad_entries.append((raw, ext))

        _kh_bytes = None
        if konstruktionshandling is not None:
            _kh_bytes = konstruktionshandling.file.read()
            try:
                validera_uppladdning(_kh_bytes, 'Konstruktionshandling', ['pdf'])
            except UppladdningFel as _e:
                raise HTTPException(400, str(_e))

        # Whitelist validation for etjanst fields
        if eldstad_typer:
            eldstad_typer = [et for et in eldstad_typer if et]
            for et in eldstad_typer:
                if et.lower() not in _ELDSTAD_TYPER_WL:
                    raise HTTPException(400, 'Okand eldstad_typ: %s' % et)
        if atgard is not None and atgard not in _ATGARD_WL:
            raise HTTPException(400, 'Okand atgard: %s' % atgard)
        if byggnadstyp_etjanst is not None and byggnadstyp_etjanst.lower() not in _BYGGNADSTYP_WL:
            raise HTTPException(400, 'Okand byggnadstyp: %s' % byggnadstyp_etjanst)
        from ..config import KUNDFLODE as _KUNDFLODE_V
        if not montor_firma:
            raise HTTPException(400, 'Entrepren\u00f6rens firmanamn saknas')
        montor_namn = None
        montor_telefon = None
        montor_epost = None
        montor_orgnr = None
        if barande_konstruktion is not None and barande_konstruktion not in _BARANDE_WL:
            raise HTTPException(400, 'Ok\u00e4nd barande_konstruktion: %s' % barande_konstruktion)
        if barande_konstruktion == 'annat':
            if not barande_konstruktion_fritext or not barande_konstruktion_fritext.strip():
                raise HTTPException(400, 'barande_konstruktion_fritext kravs nar barande_konstruktion=annat')
            if len(barande_konstruktion_fritext) > 200:
                raise HTTPException(400, 'barande_konstruktion_fritext far vara max 200 tecken')
        if forbranningsluft is not None and forbranningsluft not in _FORBRANN_WL:
            raise HTTPException(400, 'Ok\u00e4nd forbranningsluft: %s' % forbranningsluft)
        if forbranningsluft == 'annat':
            if not forbranningsluft_fritext or not forbranningsluft_fritext.strip():
                raise HTTPException(400, 'forbranningsluft_fritext kravs nar forbranningsluft=annat')
            if len(forbranningsluft_fritext) > 200:
                raise HTTPException(400, 'forbranningsluft_fritext far vara max 200 tecken')
        tung_eldstad = tung_eldstad_for(vikt_kg, reg_en_standard)
        _resolve = resolve_legal_type('eldstad', in_detaljplan_bool,
                                      rokkanal_typ=rokkanal_typ,
                                      tung_eldstad=tung_eldstad)
        _lt = _resolve['legal_type']

        fastighet = _hamta_fastighet_c(kommun_kod, trakt, block, enhet)
        if fastighet is None:
            raise HTTPException(404, 'Fastighet ej hittad')

        _kommunnamn = fastighet.get('kommunnamn') or _KNAMN.get(kommun_kod, '')
        _trakt_lm = fastighet.get('trakt') or trakt
        _fastighet = _full_beteckning(_trakt_lm, block, enhet, _kommunnamn)

        b = fastighet['bounds']

        _krav = _krav_for(kommun_kod, 'eldstad')
        _bilagekrav = _krav.get('bilagor', {})
        _profil_falt_dok = set()
        for _fd in _bilagekrav.get('falt', []) or []:
            for _k in _fd.get('dokument', []) or []:
                _profil_falt_dok.add(_k)
        _profil_har_falt = bool(_bilagekrav.get('falt', []))
        _profil_mappar_kontrollplan = (not _profil_har_falt
                                        or 'kontrollplan' in _profil_falt_dok)
        _splan_skalor = _falt_skalor(_bilagekrav, 'splan')
        _plan_skala_strikt = _krav.get('plan_skala')
        if _plan_skala_strikt is not None:
            _plan_skala = int(_plan_skala_strikt)
        else:
            _plan_skala = (_falt_skalor(_bilagekrav, 'plan') or [None])[0]
        _ortofoto_bounds = _kartram_bounds(b, skalor=_splan_skalor)

        _sidor = _hamta_sidor_parallellt(kommun_kod, trakt, block, enhet,
                                          fastighet, _ortofoto_bounds)
        byggnader = _sidor['byggnader_near']
        within_byggnader = _sidor['byggnader_within']
        granspunkter = _sidor['granspunkter']
        ortofoto_img, ortofoto_transform, _ = _sidor['ortofoto']
        vagar = _sidor['vagar'] or []

        target_poly = None
        target_bygg = None
        if building_lat is not None and building_lon is not None:
            tbx, tby = wgs84_to_sweref(building_lon, building_lat)
            target_pt = _Pt(tbx, tby)
            min_d = float('inf')
            for bygg in within_byggnader:
                bp = _to_poly(bygg['geometry'])
                if bp is not None:
                    d = bp.centroid.distance(target_pt)
                    if d < min_d:
                        min_d = d
                        target_poly = bp
                        target_bygg = bygg
        else:
            largest_area = 0
            for bygg in within_byggnader:
                bp = _to_poly(bygg['geometry'])
                if bp is not None and bp.area > largest_area:
                    largest_area = bp.area
                    target_poly = bp
                    target_bygg = bygg

        if _KUNDFLODE_V and target_bygg is not None:
            _btyp_lm = andamal_till_byggnadstyp(target_bygg.get('andamal', ''))
            if _btyp_lm:
                byggnadstyp_etjanst = _btyp_lm

        _narmaste_bostad_m = berakna_narmaste_bostad_m(target_poly, byggnader, within_byggnader)

        files = []
        extra_notes = []
        upload_warnings = []
        _saknade_rader = []

        if _KARTBAKGRUND == 'flygbild' and ortofoto_img is None:
            _flygbild_warning = (
                'Flygbilden kunde inte h\u00e4mtas. '
                'Situationsplanen visas utan flygbild.'
            )
            upload_warnings.append(_flygbild_warning)
            extra_notes.append(_flygbild_warning)

        proj_dir = os.path.join(OUTPUT_DIR, run_dir('eldstad_', trakt, block, enhet,
                                                    kommunnamn=_kommunnamn))
        os.makedirs(proj_dir, exist_ok=True)
        try:
            import json as _json_meta
            _arende_meta = {'rokkanal_typ': rokkanal_typ or 'invandig',
                             'kommun_kod': kommun_kod,
                             'arendetyp': 'eldstad'}
            _fastighet_amne = _bet(trakt, block, enhet)
            if _fastighet_amne:
                _arende_meta['fastighet'] = _fastighet_amne
            with open(os.path.join(proj_dir, 'arende.json'), 'w',
                      encoding='utf-8') as _fh:
                _json_meta.dump(_arende_meta, _fh)
        except OSError:
            pass

        if target_poly is None:
            if placement_x is not None or placement_y is not None:
                _log.warning('placement skickat men ingen byggnad hittad pa fastigheten — ignorerar')
            _placement_m = None
            _genomforing_m = None
        else:
            if placement_x is None or placement_y is None:
                raise HTTPException(400,
                    'Eldstadens placering saknas \u2014 klicka i planritningen '
                    'f\u00f6r att markera var eldstaden ska installeras')
            dot = _Pt(target_poly.bounds[0] + placement_x,
                      target_poly.bounds[1] + placement_y)
            if not target_poly.buffer(0.5).contains(dot):
                raise HTTPException(400, 'Placeringen ligger utanf\u00f6r byggnaden')
            _px_in_oklampad = placement_x
            _py_in_oklampad = placement_y
            _nx, _ny, _klampad = _klampa_placement_till_inre(
                target_poly, placement_x, placement_y,
                eld_riktning_grad=eld_riktning_grad)
            if _klampad:
                _log.info(
                    '[placering] klampad fran (%.2f, %.2f) till (%.2f, %.2f)',
                    placement_x, placement_y, _nx, _ny)
                placement_x, placement_y = _nx, _ny
            _placement_m = (placement_x, placement_y)
            _gx_pre, _gy_pre = _parse_genomforing(
                target_poly, genomforing_x, genomforing_y, rokkanal_typ,
                placement_x=_px_in_oklampad, placement_y=_py_in_oklampad)
            if _gx_pre is not None:
                _genomforing_m = (_gx_pre, _gy_pre)
            else:
                _genomforing_m = None

        p = generate_situationsplan(
            fastighet, byggnader, None,
            ortofoto_img, ortofoto_transform, granspunkter,
            os.path.join(proj_dir, 'situationsplan.png'),
            mode='eldstad', vagar=vagar, target_poly=target_poly,
            placement_m=_placement_m, beteckning=_fastighet)
        files.append(p)

        # Scaled PDF situationsplan
        splan_pdf_path = os.path.join(proj_dir, 'situationsplan.pdf')
        _, splan_scale, splan_paper = _gen_splan_pdf(
            fastighet, byggnader, None,
            ortofoto_img, ortofoto_transform, granspunkter,
            splan_pdf_path, mode='eldstad', vagar=vagar,
            target_poly=target_poly, placement_m=_placement_m,
            skalor=_splan_skalor, beteckning=_fastighet)
        files.append(splan_pdf_path)

        if _profil_mappar_kontrollplan:
            p = generate_kontrollplan_eldstad(
                trakt, block, enhet, beteckning=_fastighet,
                antal_vaningar=antal_vaningar,
                eldstad_vaning=eldstad_vaning,
                rokkanal_typ=rokkanal_typ or 'invandig',
                output_path=os.path.join(proj_dir, 'kontrollplan_eldstad.pdf'))
            files.append(p)

        if target_poly is not None:
            _rumsnamn = rum_namn.strip() or None
            _rum_ov = rum_overvaning.strip() or None
            _OK_FINNS = ('', 'ja', 'nej')
            _OK_SIDA = ('framfor', 'vanster', 'hoger', 'bakom')
            _OK_BRAN = ('', 'ja', 'nej', 'vet_ej')
            _ifinns = innervagg_finns or ''
            if _ifinns not in _OK_FINNS:
                raise HTTPException(400, 'ogiltigt innervagg_finns')
            _ibran = innervagg_brannbar or ''
            if _ibran not in _OK_BRAN:
                raise HTTPException(400, 'ogiltigt innervagg_brannbar')
            _rawsidor = (innervagg_sidor or '').strip()
            _sidor = [s for s in _rawsidor.split(',') if s] if _rawsidor else []
            for _s in _sidor:
                if _s not in _OK_SIDA:
                    raise HTTPException(400, 'ogiltigt innervagg_sidor')
            _avst_map = _parse_innervagg_avstand_m(
                innervagg_avstand_m, _OK_SIDA)
            _vaggsvar = {
                'riktning_grad': eld_riktning_grad,
                'innervagg_finns': _ifinns,
                'sidor': _sidor,
                'brannbar': _ibran,
                'ytterv_material': ytterv_material,
                'innervagg_avstand_m': _avst_map,
            }
            _sk_bredd_plan = (float(skorsten_bredd_m)
                               if skorsten_bredd_m is not None else None)
            p = generate_planritning_inomhus(
                target_poly,
                object_pos_m=_placement_m,
                skorsten_pos_m=_genomforing_m,
                skorsten_bredd_m=_sk_bredd_plan,
                object_type='eldstad',
                antal_vaningar=antal_vaningar,
                eldstad_vaning=eldstad_vaning,
                trakt=trakt, block=block, enhet=enhet,
                output_path=os.path.join(proj_dir, 'planritning_inomhus.png'),
                beteckning=_fastighet,
                rumsnamn=_rumsnamn, rum_overvaning=_rum_ov,
                vaggsvar=_vaggsvar)
            files.append(p)

            # Scaled PDF planritning
            plan_pdf_result = _gen_plan_pdf(
                target_poly, object_pos_m=_placement_m,
                skorsten_pos_m=_genomforing_m,
                skorsten_bredd_m=_sk_bredd_plan,
                object_type='eldstad',
                antal_vaningar=antal_vaningar, eldstad_vaning=eldstad_vaning,
                trakt=trakt, block=block, enhet=enhet,
                output_path=os.path.join(proj_dir, 'planritning_inomhus.pdf'),
                skala=_plan_skala, beteckning=_fastighet,
                rumsnamn=_rumsnamn, rum_overvaning=_rum_ov,
                vaggsvar=_vaggsvar, kommunnamn=_kommunnamn,
                auto_skala=(_plan_skala_strikt is None),
                tillat_a2=(_plan_skala_strikt is not None))
            if plan_pdf_result[0] is not None:
                files.append(plan_pdf_result[0])
            else:
                upload_warnings.append(plan_pdf_result[1])
                extra_notes.append(plan_pdf_result[1])
        else:
            msg = ('Planritning saknas \u2014 bifoga planritning som visar '
                   'eldstadens och r\u00f6kkanalens placering')
            upload_warnings.append(msg)
            extra_notes.append(msg)

        from startklart.rules.fasad import fasadritning_niva as _fasad_niva
        _fasad_krav = _fasad_niva(kommun_kod, rokkanal_typ) == 'kravs'
        if _fasad_entries:
            for i, (raw, ext) in enumerate(_fasad_entries, 1):
                if ext in ('.png', '.jpg', '.jpeg'):
                    data = _bild_till_pdf_bytes(raw)
                    out_name = 'fasadritning_%d.pdf' % i
                else:
                    data = raw
                    out_name = 'fasadritning_%d%s' % (i, ext)
                out_path = os.path.join(proj_dir, out_name)
                with open(out_path, 'wb') as fh:
                    fh.write(data)
                files.append(out_path)
        elif (not _fasad_entries and takform is not None
                and vagghojd_m is not None and target_poly is not None
                and placement_x is not None and placement_y is not None):
            _validera_fasad_falt(takform, vagghojd_m, taklutning_grader,
                                  nockhojd_m,
                                  skorsten_beskrivning,
                                  befintlig_skorsten_hojd_over_tak_m)
            from startklart.generators.fasadritning import (
                rita_fasadritning as _rf)
            _gx_gen, _gy_gen = _parse_genomforing(
                target_poly, genomforing_x, genomforing_y, rokkanal_typ,
                placement_x=_px_in_oklampad, placement_y=_py_in_oklampad)
            _fasad_skala = _krav.get('fasad_skala') if isinstance(_krav, dict) else None
            _d_fasad = _bygg_fasad_dict(
                target_poly, placement_x, placement_y,
                _kommunnamn, _fastighet, rokkanal_typ, takform,
                vagghojd_m, taklutning_grader, nockhojd_m,
                skorsten_beskrivning,
                befintlig_skorsten_hojd_over_tak_m,
                skorsten_bredd_m=skorsten_bredd_m,
                genomforing_x=_gx_gen, genomforing_y=_gy_gen,
                fasad_skala=_fasad_skala)
            try:
                _pdf_b, _, _fasad_meta = _rf(_d_fasad)
            except ValueError as _e:
                raise HTTPException(400, 'fasadritning: %s' % str(_e))
            _fp = os.path.join(proj_dir, 'fasadritning_1.pdf')
            with open(_fp, 'wb') as fh:
                fh.write(_pdf_b)
            files.append(_fp)
            try:
                with open(os.path.join(proj_dir, 'fasadritning_meta.json'),
                          'w', encoding='utf-8') as _fh:
                    _json_meta.dump(_fasad_meta, _fh)
            except OSError:
                pass
            if _fasad_meta.get('form_varning'):
                upload_warnings.append(
                    'Huset \u00e4r inte rektangul\u00e4rt. '
                    'Fasadritningen visar huset f\u00f6renklat som en rektangel. '
                    'Kontrollera ritningen eller ladda upp en egen.')
            if (_fasad_meta.get('uppfyllt') is False
                    and _fasad_meta.get('nvi_min_over_taktackning_m') is not None):
                upload_warnings.append(
                    'Under kravet (BFS 2024:7 4 kap. 16 \u00a7): minst %s m '
                    '\u00f6ver takt\u00e4ckningen enligt tillverkarnas '
                    'anvisningar.'
                    % ('%.1f' % float(
                        _fasad_meta['nvi_min_over_taktackning_m'])
                       ).replace('.', ','))
            _skt = _krav.get('skorsten_kommuntext') if isinstance(_krav, dict) else None
            _sk_topp = _fasad_meta.get('skorsten_topp_m')
            _nock = _fasad_meta.get('nockhojd_m')
            _under_nock = (_sk_topp is not None and _nock is not None
                           and float(_sk_topp) < float(_nock))
            _ny_skorsten = befintlig_skorsten_hojd_over_tak_m is None
            if _under_nock and _ny_skorsten:
                upload_warnings.append(
                    'Flera skorstenstillverkare (bl.a. NVI 3000, Premodul) '
                    'anger att mynningen ska n\u00e5 \u00f6ver nock. '
                    'Kontrollera monteringsanvisningen f\u00f6r den '
                    'skorsten du monterar.')
            if _under_nock and _skt:
                from ..utils.beteckning import kommunnamn_fullt as _knfull
                _kn_fullt = _knfull(_kommunnamn or '')
                _txt = ('%s skriver att skorstenen ska vara "%s".'
                        % (_kn_fullt, _skt))
                if 'Kommunen kan beg' not in _skt:
                    _txt = _txt + ' Kommunen kan beg\u00e4ra komplettering.'
                upload_warnings.append(_txt)

        # Konstruktionshandling: include if uploaded; note if required but missing
        konstruktionshandling_behovs = tung_eldstad or rokkanal_typ == 'utanpaliggande'
        if _kh_bytes is not None:
            kh_path = os.path.join(proj_dir, 'konstruktionshandling.pdf')
            with open(kh_path, 'wb') as fh:
                fh.write(_kh_bytes)
            files.append(kh_path)
        elif konstruktionshandling_behovs:
            msg = 'Konstruktionshandling saknas \u2014 bifoga konstruktionshandling f\u00f6r tung eldstad / utanp\u00e5liggande skorsten'
            upload_warnings.append(msg)
            extra_notes.append(msg)
            _saknade_rader.append({
                'nyckel': 'konstruktionshandling',
                'etikett': 'Konstruktionshandling',
                'niva': 'kravs',
                'text': msg,
            })

        dop_eld_path = os.path.join(proj_dir, 'prestandadeklaration_eldstad.pdf')
        with open(dop_eld_path, 'wb') as fh:
            fh.write(dop_eld_bytes)
        files.append(dop_eld_path)

        if dop_sk_bytes is not None:
            dop_sk_path = os.path.join(proj_dir, 'prestandadeklaration_skorsten.pdf')
            with open(dop_sk_path, 'wb') as fh:
                fh.write(dop_sk_bytes)
            files.append(dop_sk_path)

        # Warnings for missing etjanst fields
        _em_pre = _etjanst_mapp(kommun_kod)
        if not atgard:
            upload_warnings.append('\u00c5tg\u00e4rd (vad vill du g\u00f6ra) saknas \u2014 obligatoriskt i e-tj\u00e4nsten')
        if not byggnadstyp_etjanst and _em_pre.get('byggnadstyp'):
            upload_warnings.append('Byggnadstyp saknas \u2014 obligatoriskt i e-tj\u00e4nsten')

        # File size warnings
        for f in files:
            if os.path.exists(f) and os.path.getsize(f) > 10 * 1024 * 1024:
                upload_warnings.append('Fil %s \u00f6verskrider 10 MB \u2014 e-tj\u00e4nsten kanske inte accepterar den' % os.path.basename(f))

        # Foton: validering (endast bild), EXIF-strip, max 10 MB
        if foton:
            _foto_raw = []
            for foto in foton:
                raw = foto.file.read()
                try:
                    validera_uppladdning(raw, 'Foto', ['png', 'jpeg'])
                except UppladdningFel as _e:
                    raise HTTPException(400, str(_e))
                _foto_raw.append(raw)
            for i, raw in enumerate(_foto_raw, 1):
                if len(raw) > 10 * 1024 * 1024:
                    upload_warnings.append(
                        'Foto %d overskrider 10 MB och hoppas over' % i)
                    continue
                clean = _strip_exif(raw)
                foto_path = os.path.join(proj_dir, 'foto_%d.jpg' % i)
                with open(foto_path, 'wb') as fh:
                    fh.write(clean)
                files.append(foto_path)

        _montor_dict = None
        if montor_firma:
            _montor_dict = {
                'firma': montor_firma or '',
                'orgnr': '',
                'namn': '',
                'telefon': '',
                'epost': '',
            }

        # Fullmakt: genereras bara i ombudsmodellen
        if OMBUDSMODELL == 'startklart':
            fm_path = os.path.join(proj_dir, 'fullmakt.pdf')
            fm_warnings = []
            generate_fullmakt(
                trakt=trakt, block=block, enhet=enhet,
                arendetyp='Anm\u00e4lan \u2013 Installation av eldstad',
                startklart_firma=STARTKLART_FIRMA,
                startklart_orgnr=STARTKLART_ORGNR,
                montor=_montor_dict,
                warnings_out=fm_warnings,
                output_path=fm_path,
            )
            upload_warnings.extend(fm_warnings)
            files.append(fm_path)

        _pdf_stems = set()
        for _f in files:
            if _f.endswith('.pdf'):
                _pdf_stems.add(os.path.splitext(os.path.basename(_f))[0])
        rel = [os.path.relpath(_f, OUTPUT_DIR) for _f in files
               if not (_f.endswith('.png') and os.path.splitext(
                   os.path.basename(_f))[0] in _pdf_stems)]

        # Build etjanst dict — field IDs and question texts from byggr json mapping
        _em = _etjanst_mapp(kommun_kod)
        _atgard_alts_fallback = {
            'installation': 'Installation av eldstad eller r\u00f6kkanal',
            'vasentlig_andring': 'V\u00e4sentlig \u00e4ndring av eldstad eller r\u00f6kkanal',
        }

        etjanst_falt = []
        if atgard:
            _em_atg = _em.get('atgard', {})
            _atgard_text = (_em_atg.get('alternativ') or {}).get(atgard) or _atgard_alts_fallback.get(atgard, atgard)
            etjanst_falt.append(_em_entry(_em, 'atgard', 'Vad vill du g\u00f6ra', _atgard_text))
        if byggnadstyp_etjanst and 'byggnadstyp' in _em:
            _em_btyp = _em.get('byggnadstyp', {})
            _btyp_text = ((_em_btyp.get('alternativ') or {}).get(byggnadstyp_etjanst)
                          or {'enbostadshus': 'Enbostadshus', 'flerbostadshus': 'Flerbostadshus',
                              'fritidshus': 'Fritidshus', 'tvabostadshus': 'Tv\u00e5bostadshus',
                              'annat': 'Annat'}.get(byggnadstyp_etjanst, byggnadstyp_etjanst))
            etjanst_falt.append(_em_entry(_em, 'byggnadstyp', 'Byggnadstyp', _btyp_text))
        if tillverkare and modell and 'marke_modell' in _em:
            etjanst_falt.append(_em_entry(_em, 'marke_modell', 'M\u00e4rke och modell', '%s %s' % (tillverkare, modell)))
        if vikt_kg is not None and 'vikt' in _em:
            etjanst_falt.append(_em_entry(_em, 'vikt', 'Vikt', '%.0f kg' % vikt_kg))
        if barande_konstruktion and 'konstruktion' in _em:
            if barande_konstruktion == 'annat':
                _barande_label = barande_konstruktion_fritext or '\u2013'
            else:
                _barande_label = _BARANDE_ETIKETT.get(barande_konstruktion) or barande_konstruktion
            etjanst_falt.append(_em_entry(_em, 'konstruktion', 'Konstruktion eldstaden placeras p\u00e5', _barande_label))
        if montor_firma and 'installator' in _em:
            etjanst_falt.append(_em_entry(_em, 'installator', 'Vem/vilket f\u00f6retag som installerar', montor_firma))
        if forbranningsluft and 'forbranningsluft' in _em:
            if forbranningsluft == 'annat':
                _forbrann_label = forbranningsluft_fritext or '\u2013'
            else:
                _forbrann_label = _FORBRANN_ETIKETT.get(forbranningsluft) or forbranningsluft
            etjanst_falt.append(_em_entry(_em, 'forbranningsluft', 'Hur f\u00f6rbr\u00e4nningsluft tillf\u00f6rs', _forbrann_label))
        if 'eldstadstyp' in _em:
            _eldtyp_alts = _em.get('eldstadstyp', {}).get('alternativ') or {}
            _etyper = list(eldstad_typer) if eldstad_typer else []
            if _etyper:
                _etkryss = ', '.join(_eldtyp_alts.get(t, t) for t in _etyper)
                _eldtyp_text = 'Kryssa ' + _etkryss
            else:
                _eldtyp_text = 'Kryssa den typ som st\u00e4mmer, t.ex. Braskamin'
            etjanst_falt.append(_em_entry(_em, 'eldstadstyp',
                'Vilken typ av eldstad eller r\u00f6kkanal g\u00e4ller anm\u00e4lan?',
                _eldtyp_text))
        # Tilluft serverside: alltid baserat pa narmaste_bostad_m (klientvarde ignoreras)
        if _narmaste_bostad_m is not None and _narmaste_bostad_m >= GRANNHUS_TILLUFT_M:
            _tilluft_text = _tilluft_auto_nej_tekst(_narmaste_bostad_m)
            etjanst_falt.append(_em_entry(_em, 'tilluftsintag', 'Tilluftsintag p\u00e5 grannhus', _tilluft_text))
        elif _narmaste_bostad_m is not None:
            _tilluft_text = _tilluft_narmaste_text(_narmaste_bostad_m)
            etjanst_falt.append(_em_entry(_em, 'tilluftsintag', 'Tilluftsintag p\u00e5 grannhus', _tilluft_text))
        _fasad_pav = _krav.get('fasad_paverkas')
        if _fasad_pav and rokkanal_typ:
            _fap_varde = _fasad_pav.get('mappning', {}).get(rokkanal_typ)
            _fap_falt = _fasad_pav.get('falt')
            if _fap_varde and _fap_falt:
                _fap_em = _em.get('fasad_paverkas', {})
                etjanst_falt.append({
                    'etikett': _fap_em.get('etikett', 'P\u00e5verkas fasad?'),
                    'varde': _fap_varde,
                    'falt_id': _fap_em.get('falt_id', _fap_falt),
                })

        # Build logical document dict for bygg_bilagor
        _dokument = {}
        _files_set = list(files)
        # situationsplan: prefer PDF
        for _f in _files_set:
            if os.path.basename(_f) == 'situationsplan.pdf':
                _dokument['situationsplan'] = _f
                break
        if 'situationsplan' not in _dokument:
            for _f in _files_set:
                if os.path.basename(_f) == 'situationsplan.png':
                    _dokument['situationsplan'] = _f
                    break
        # planritning: prefer PDF
        for _f in _files_set:
            if os.path.basename(_f) == 'planritning_inomhus.pdf':
                _dokument['planritning'] = _f
                break
        if 'planritning' not in _dokument:
            for _f in _files_set:
                if os.path.basename(_f) in ('planritning.png', 'planritning_inomhus.png'):
                    _dokument['planritning'] = _f
                    break
        _fasad_files = [_f for _f in _files_set
                        if os.path.basename(_f).startswith('fasadritning_')
                        or os.path.basename(_f).startswith('fasad_')]
        if _fasad_files:
            _dokument['fasad'] = _fasad_files
        for _f in _files_set:
            if os.path.basename(_f) == 'prestandadeklaration_eldstad.pdf':
                _dokument['dop_eldstad'] = _f
                break
        for _f in _files_set:
            if os.path.basename(_f) == 'prestandadeklaration_skorsten.pdf':
                _dokument['dop_skorsten'] = _f
                break
        for _f in _files_set:
            if os.path.basename(_f) in ('kontrollplan_eldstad.pdf',
                                         'kontrollplan.pdf'):
                _dokument['kontrollplan'] = _f
                break
        for _f in _files_set:
            if os.path.basename(_f) == 'konstruktionshandling.pdf':
                _dokument['konstruktionshandling'] = _f
                break
        for _f in _files_set:
            if os.path.basename(_f) == 'fullmakt.pdf':
                _dokument['fullmakt'] = _f
                break

        etjanst_bilagor, _bilaga_warnings = _bygg_bilagor(_bilagekrav, _dokument)
        upload_warnings.extend(_bilaga_warnings)

        from startklart.mejl.upload import saknade_handlingar as _saknade
        _fasad_text = (_krav.get('fasad_text') or '').strip()
        for _s in _saknade(kommun_kod, 'eldstad', _dokument,
                            rokkanal_typ=rokkanal_typ):
            if _s['niva'] == 'kravs':
                msg = '%s saknas' % _s['etikett']
                if _s.get('nyckel') == 'fasad' and _fasad_text:
                    msg = '%s \u2014 %s' % (msg, _fasad_text)
            else:
                msg = 'Valfritt: %s saknas' % _s['etikett']
            upload_warnings.append(msg)
            extra_notes.append(msg)
            _saknade_rader.append({
                'nyckel': _s['nyckel'],
                'etikett': _s['etikett'],
                'niva': _s['niva'],
                'text': msg,
            })

        # Convert absolute paths to relative in alternativ→falt→filer
        for alt in etjanst_bilagor:
            for entry in alt.get('falt', []):
                entry['filer'] = [
                    os.path.relpath(f, OUTPUT_DIR) if os.path.isabs(f) else f
                    for f in entry.get('filer', [])
                ]

        _notering = _bilagekrav.get('notering')
        etjanst_dict = {
            'falt': etjanst_falt,
            'bilagor': etjanst_bilagor,
            'varningar': [],
        }
        if _notering:
            etjanst_dict['notering'] = _notering

        kundguide_path = None
        kundguide_ej_ver = []
        etjanst_pdf = os.path.join(proj_dir, 'etjanst_underlag.pdf')
        generate_etjanst_underlag(etjanst_dict, etjanst_pdf, beteckning=_fastighet)

        if OMBUDSMODELL != 'startklart':
            from startklart.mejl.upload import etjanst_lank as _elank
            _etjanst_url = _elank(kommun_kod)
            kundguide_path = os.path.join(proj_dir, 'kundguide.pdf')
            _zip_entries_plan = _plan_zip_entries(None, _dokument, _krav)
            _arcname_map = {os.path.basename(src): arcname
                            for src, arcname in _zip_entries_plan}
            _zip_filnamn = [arc for _s, arc in _zip_entries_plan
                             if arc != 'kundguide.pdf']
            from ..config import KUNDFLODE as _KUNDFLODE_CFG
            _fragor_doljd = bool(_KUNDFLODE_CFG)
            _fastighet_versaler = _full_beteckning(
                _trakt_lm, block, enhet, '').upper()
            _kundguide_noter = [
                str(n).replace('<BETECKNING>', _fastighet_versaler)
                for n in (_krav.get('kundguide_noter', []) or [])
            ]
            _skt_g = _krav.get('skorsten_kommuntext') if isinstance(_krav, dict) else None
            try:
                _fm = _fasad_meta
            except NameError:
                _fm = None
            if _fm is not None:
                _sk_topp_g = _fm.get('skorsten_topp_m')
                _nock_g = _fm.get('nockhojd_m')
                _under_nock_g = (_sk_topp_g is not None
                                 and _nock_g is not None
                                 and float(_sk_topp_g) < float(_nock_g))
                _ny_skorsten_g = (
                    befintlig_skorsten_hojd_over_tak_m is None)
                if _under_nock_g and _ny_skorsten_g:
                    _kundguide_noter.append(
                        'Flera skorstenstillverkare (bl.a. NVI 3000, '
                        'Premodul) anger att mynningen ska n\u00e5 '
                        '\u00f6ver nock. Kontrollera '
                        'monteringsanvisningen f\u00f6r den skorsten '
                        'du monterar.')
                if _under_nock_g and _skt_g:
                    from ..utils.beteckning import kommunnamn_fullt as _knfull_g
                    _kn_fullt_g = _knfull_g(_kommunnamn or '')
                    _txt_g = ('%s skriver att skorstenen ska vara "%s".'
                              % (_kn_fullt_g, _skt_g))
                    if 'Kommunen kan beg' not in _skt_g:
                        _txt_g = _txt_g + ' Kommunen kan beg\u00e4ra komplettering.'
                    _kundguide_noter.append(_txt_g)
            _, kundguide_ej_ver = _gen_kundguide(
                kommun_kod=kommun_kod,
                arendetyp='eldstad',
                kommunnamn=_kommunnamn,
                etjanst_url=_etjanst_url,
                etjanst_falt=etjanst_falt,
                dokument=_dokument,
                output_path=kundguide_path,
                beteckning=_fastighet,
                noter=_kundguide_noter,
                arcname_map=_arcname_map,
                montor_namn='',
                montor_firma=montor_firma or '',
                montor_tel='',
                montor_epost='',
                zip_filnamn=_zip_filnamn,
                rokkanal_typ=rokkanal_typ,
                kundflode=_KUNDFLODE_CFG,
                fragor_doljd=_fragor_doljd,
            )
            if kundguide_ej_ver:
                upload_warnings.append(
                    'Kundguide: \u00f6l f\u00f6ljande steg ej verifierade f\u00f6r '
                    'privatperson: %s' % ', '.join(kundguide_ej_ver))

        # Zip for customer download
        from ..utils.beteckning import kommunnamn_slug as _kslug
        _bl_clean = block.strip() if block else ''
        _zip_name = '%s_%s_eldstad.zip' % (
            _kslug(_kommunnamn) if _kommunnamn else 'okand',
            proj_slug(trakt, _bl_clean, enhet))
        zip_path = _bygg_zip(proj_dir, kundguide_path, _dokument, _krav,
                             zip_name=_zip_name)

        try:
            import zipfile as _zipfile
            with _zipfile.ZipFile(zip_path) as _zf:
                _zip_count = len(_zf.namelist())
        except (OSError, _zipfile.BadZipFile):
            _zip_count = 0

        from startklart.rules.observera import sortera_observera as _sortera
        _warnings_sorted = _sortera(validation['warnings'] + upload_warnings)
        return {
            'run_id': os.path.basename(proj_dir),
            'files': rel,
            'zip': os.path.relpath(zip_path, OUTPUT_DIR),
            'zip_bytes': os.path.getsize(zip_path) if os.path.exists(zip_path) else 0,
            'zip_count': _zip_count,
            'warnings': _warnings_sorted,
            'saknade': _saknade_rader,
            'etjanst': etjanst_dict,
            'etjanst_underlag': (os.path.relpath(etjanst_pdf, OUTPUT_DIR)
                                 if etjanst_pdf else None),
            'kundguide': (os.path.relpath(kundguide_path, OUTPUT_DIR)
                          if kundguide_path else None),
            'kundguide_ej_verifierade': kundguide_ej_ver,
            'dop_meta': dop_meta,
        }
    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(500, str(e))


def _forvarm_bakgrund(kommun_kod, trakt, block, enhet):
    def _kor():
        fast = _try(lambda: _hamta_fastighet_c(kommun_kod, trakt, block, enhet))
        if not fast:
            return
        krav = _try(lambda: _krav_for(kommun_kod, 'eldstad')) or {}
        skalor = _falt_skalor(krav.get('bilagor', {}), 'splan')
        bounds = _kartram_bounds(fast['bounds'], skalor=skalor)
        _hamta_sidor_parallellt(kommun_kod, trakt, block, enhet, fast, bounds)
    _threading.Thread(target=_kor, daemon=True).start()


class KonstruktionshandlingRequest(BaseModel):
    vikt_kg: Optional[float] = None
    rokkanal_typ: Optional[str] = None
    tung_eldstad: Optional[bool] = None


@router.post('/eldstad/konstruktionshandling')
def api_eldstad_konstruktionshandling(req: KonstruktionshandlingRequest):
    from ..rules.konstruktionshandling import berakna
    return berakna(req.vikt_kg, req.rokkanal_typ, req.tung_eldstad)


class FasadvalRequest(BaseModel):
    kommun_kod: str
    rokkanal_typ: str
    arendetyp: Optional[str] = 'eldstad'


@router.post('/eldstad/fasadval')
def api_eldstad_fasadval(req: FasadvalRequest):
    from ..rules.fasadval import fasadval
    return fasadval(req.kommun_kod, req.rokkanal_typ,
                    req.arendetyp or 'eldstad')


@router.post('/eldstad/forvarm', status_code=202)
async def api_eldstad_forvarm(
    kommun_kod: str = Form(...),
    trakt: str = Form(...),
    block: str = Form(''),
    enhet: str = Form(...),
):
    try:
        _forvarm_bakgrund(kommun_kod, trakt, block, enhet)
    except Exception:
        pass
    from fastapi import Response
    return Response(status_code=202)


@router.post('/eldstad/fasad_forhandsvisning')
def api_fasad_forhandsvisning(
    kommun_kod: str = Form(...),
    beteckning: str = Form(...),
    rokkanal_typ: str = Form('befintlig'),
    polygon_json: str = Form(...),
    placement_x: str = Form(...),
    placement_y: str = Form(...),
    genomforing_x: Optional[str] = Form(None),
    genomforing_y: Optional[str] = Form(None),
    takform: Optional[str] = Form(None),
    vagghojd_m: Optional[str] = Form(None),
    taklutning_grader: Optional[str] = Form(None),
    nockhojd_m: Optional[str] = Form(None),
    skorsten_beskrivning: Optional[str] = Form(None),
    befintlig_skorsten_hojd_over_tak_m: Optional[str] = Form(None),
    skorsten_bredd_m: Optional[str] = Form(None),
    eld_riktning_grad: Optional[float] = Form(None),
    request: Request = None,
):
    if kommun_kod not in _PILOTKOMMUNER:
        raise HTTPException(422, _PILOT_TEXT)
    vagghojd_m = _normalisera_tal('vagghojd_m', vagghojd_m)
    taklutning_grader = _normalisera_tal('taklutning_grader', taklutning_grader)
    nockhojd_m = _normalisera_tal('nockhojd_m', nockhojd_m)
    befintlig_skorsten_hojd_over_tak_m = _normalisera_tal(
        'befintlig_skorsten_hojd_over_tak_m',
        befintlig_skorsten_hojd_over_tak_m)
    skorsten_bredd_m = _normalisera_tal('skorsten_bredd_m', skorsten_bredd_m)
    takform = takform or None
    skorsten_beskrivning = skorsten_beskrivning or None
    _validera_fasad_falt(takform, vagghojd_m, taklutning_grader,
                          nockhojd_m,
                          skorsten_beskrivning,
                          befintlig_skorsten_hojd_over_tak_m)
    try:
        coords = json.loads(polygon_json)
    except (ValueError, TypeError):
        raise HTTPException(400, 'polygon_json: ogiltig JSON')
    if not isinstance(coords, list) or len(coords) < 3:
        raise HTTPException(400, 'polygon_json: minst 3 h\u00f6rn kr\u00e4vs')
    from shapely.geometry import Polygon as _Pg
    try:
        target_poly = _Pg([(float(c[0]), float(c[1])) for c in coords])
    except (ValueError, TypeError, IndexError):
        raise HTTPException(400, 'polygon_json: ogiltiga koordinater')
    try:
        px = float(str(placement_x).replace(',', '.'))
        py = float(str(placement_y).replace(',', '.'))
    except (ValueError, TypeError):
        raise HTTPException(400, 'placement_x/y: m\u00e5ste vara tal')
    _px_in_oklampad = px
    _py_in_oklampad = py
    _nx, _ny, _ = _klampa_placement_till_inre(
        target_poly, px, py, eld_riktning_grad=eld_riktning_grad)
    px, py = _nx, _ny
    gx_val, gy_val = _parse_genomforing(
        target_poly, genomforing_x, genomforing_y, rokkanal_typ,
        placement_x=_px_in_oklampad, placement_y=_py_in_oklampad)
    _kn_namn = _KNAMN.get(kommun_kod, '')
    _krav_fv = _try(lambda: _krav_for(kommun_kod, 'eldstad')) or {}
    _fasad_skala_fv = _krav_fv.get('fasad_skala') if isinstance(_krav_fv, dict) else None
    _d_fasad = _bygg_fasad_dict(
        target_poly, px, py, _kn_namn, beteckning, rokkanal_typ, takform,
        vagghojd_m, taklutning_grader, nockhojd_m,
        skorsten_beskrivning,
        befintlig_skorsten_hojd_over_tak_m,
        skorsten_bredd_m=skorsten_bredd_m,
        genomforing_x=gx_val, genomforing_y=gy_val,
        fasad_skala=_fasad_skala_fv)
    _d_fasad['_forhandsvisning'] = True
    from startklart.generators.fasadritning import rita_fasadritning as _rf
    try:
        _, png_bytes, meta = _rf(_d_fasad)
    except ValueError as _e:
        raise HTTPException(400, 'fasadritning: %s' % str(_e))
    import base64 as _b64
    from startklart.rules.fasad_text import bygg_fasad_texter as _fasad_texter
    _texter = _fasad_texter(
        rokkanal_typ,
        meta.get('nvi_min_over_taktackning_m'),
        meta.get('nvi_fall'),
        meta.get('skorsten_topp_m'),
        meta.get('nockhojd_m'))
    return {
        'png_base64': _b64.b64encode(png_bytes).decode('ascii'),
        'meta': {
            'nockhojd_m': meta.get('nockhojd_m'),
            'skorsten_topp_m': meta.get('skorsten_topp_m'),
            'langsida_mm': meta.get('langsida_mm'),
            'gavel_mm': meta.get('gavel_mm'),
            'taklutning_grader': meta.get('taklutning_grader'),
            'fasad_vaderstreck_langsida': meta.get('fasad_vaderstreck_langsida'),
            'fasad_vaderstreck_gavel': meta.get('fasad_vaderstreck_gavel'),
            'vy_langsida_vagg': meta.get('vy_langsida_vagg'),
            'vy_gavel_vagg': meta.get('vy_gavel_vagg'),
            'vy_langsida_flip': meta.get('vy_langsida_flip'),
            'vy_gavel_flip': meta.get('vy_gavel_flip'),
            'sidformat': meta.get('sidformat'),
            'skorsten_x_m_i_langsida_vy': meta.get('skorsten_x_m_i_langsida_vy'),
            'skorsten_x_m_i_gavel_vy': meta.get('skorsten_x_m_i_gavel_vy'),
            'skorsten_x_m': meta.get('skorsten_x_m') if 'skorsten_x_m' in meta else _d_fasad['skorsten_x_m'],
            'skorsten_y_m': meta.get('skorsten_y_m') if 'skorsten_y_m' in meta else _d_fasad['skorsten_y_m'],
            'skorsten_over_nock_m': meta.get('skorsten_over_nock_m'),
            'skorsten_over_takbelaggning_m': meta.get('skorsten_over_takbelaggning_m'),
            'nvi_fall': meta.get('nvi_fall'),
            'nvi_min_over_taktackning_m': meta.get('nvi_min_over_taktackning_m'),
            'nvi_min_over_nock_m': meta.get('nvi_min_over_nock_m'),
            'motivering': meta.get('motivering'),
            'nvi_kalla': meta.get('nvi_kalla'),
            'uppfyllt': meta.get('uppfyllt'),
            'a_punkt_m': meta.get('a_punkt_m'),
            'a_matt_m': meta.get('a_matt_m'),
            'genomforing_orsak': meta.get('genomforing_orsak'),
            'genomforing_x_m': meta.get('genomforing_x_m'),
            'genomforing_y_m': meta.get('genomforing_y_m'),
            'avstand_cc_nock_m': meta.get('avstand_cc_nock_m'),
            'befintlig_hojd_over_tak_m': meta.get('befintlig_hojd_over_tak_m'),
            'nvi_krav_over_tak_m': meta.get('nvi_krav_over_tak_m'),
            'bfs_skorsten_rad': _texter['bfs_skorsten_rad'],
            'bfs_varning_ny': _texter['bfs_varning_ny'],
            'bfs_krav_befintlig': _texter['bfs_krav_befintlig'],
            'bfs_varning_befintlig': _texter['bfs_varning_befintlig'],
            'mynning_rad': _texter['mynning_rad'],
        },
    }
