# -*- coding: utf-8 -*-
'''Session 615d AUX: paket for TABY LAH\u00c4LL 12:9 (0160) for utskick.

Samma scenario som 615c AUV men med trakt 'LAH\u00c4LL' (med \u00e4) sa att
PDF:er visar 'Lah\u00e4ll 12:9' och 'T\u00e4by Lah\u00e4ll 12:9' i stallet for ASCII.
'''
import io
import json
import os
import shutil
import sys
import zipfile

import requests

ROOT = '/Users/max/StartKlart'
sys.path.insert(0, ROOT)

BASE = os.environ.get('E2E_BASE', 'http://localhost:8000')
OUT = os.path.join(ROOT, 'output', 'utskick_2026-11-23', 'lahall')
os.makedirs(OUT, exist_ok=True)

TRAKT = 'LAH\u00c4LL'


def _png(pdf_bytes, prefix, dpi=120):
    import pymupdf
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    ut = []
    for i, sida in enumerate(doc, 1):
        mat = pymupdf.Matrix(dpi / 72.0, dpi / 72.0)
        pix = sida.get_pixmap(matrix=mat)
        suffix = '' if doc.page_count == 1 else '_blad%d' % i
        p = prefix + suffix + '.png'
        with open(p, 'wb') as fh:
            fh.write(pix.tobytes('png'))
        ut.append(p)
    doc.close()
    return ut


def _byggnad():
    r = requests.post(BASE + '/fastighet/search', json={
        'kommun_kod': '0160', 'trakt': TRAKT,
        'block': '12', 'enhet': '9'}, timeout=180)
    r.raise_for_status()
    bs = r.json().get('byggnader') or []
    from shapely.geometry import Polygon
    biggest, area = None, 0.0
    for b in bs:
        if not b.get('on_property'):
            continue
        co = b.get('coords_sweref') or []
        if len(co) < 3:
            continue
        po = Polygon(co)
        if not po.is_valid:
            po = po.buffer(0)
        if po.area > area:
            area, biggest = po.area, po
    return biggest


def _pid(kat, varumarke, modell):
    r = requests.get(
        BASE + '/api/produkter/%s/modeller?varumarke=%s' % (kat, varumarke),
        timeout=60)
    r.raise_for_status()
    for m in r.json().get('modeller', []):
        if (m.get('visningsnamn') or m.get('modell') or '').strip() == modell:
            return m.get('produkt_id') or m.get('id')
    raise SystemExit('STOPP: saknar %s %s' % (varumarke, modell))


def _placement_near_nock(poly):
    from shapely.affinity import translate as _translate
    from startklart.generators.fasad_geometri import byggnad_matt
    from startklart.rules.placering_zoner import (
        klampa_till_inre as _klampa,
        auto_riktning_grad as _auto_rikt,
    )
    langd, bredd, _ = byggnad_matt(poly)
    mnx, mny, mxx, mxy = poly.bounds
    bw = mxx - mnx
    bh = mxy - mny
    px, py = bw / 2.0, bh / 2.0
    _local = _translate(poly, xoff=-poly.bounds[0], yoff=-poly.bounds[1])
    _rg = _auto_rikt(_local, px, py)
    nx, ny, _ = _klampa(_local, px, py, riktning_grad=_rg)
    return nx, ny, (langd, bredd)


def main():
    poly = _byggnad()
    px, py, (langd, bredd) = _placement_near_nock(poly)
    print('byggnad: langd=%.2f bredd=%.2f  placement=(%.2f, %.2f)'
          % (langd, bredd, px, py))

    eld_pid = _pid('eldstad', 'Contura', 'i8')
    sk_pid = _pid('skorsten', 'NVI', 'NVI 3000')
    data = {
        'kommun_kod': '0160',
        'trakt': TRAKT, 'block': '12', 'enhet': '9',
        'produkt_id': eld_pid,
        'sk_produkt_id': sk_pid,
        'rokror_diameter_mm': '150',
        'rokkanal_typ': 'invandig',
        'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '070-000 00 00',
        'montor_epost': 'info@startklart.ai',
        'takform': 'sadeltak',
        'vagghojd_m': '2.6',
        'taklutning_grader': '27.0',
        'tilluftsintag_grannhus': 'Nej',
        'placement_x': str(px),
        'placement_y': str(py),
    }
    r = requests.post(BASE + '/api/generate/eldstad', data=data, timeout=600)
    if r.status_code != 200:
        print('HTTP', r.status_code, r.text[:800])
        sys.exit(1)
    body = r.json()
    zip_rel = body.get('zip')
    print('ZIP:', zip_rel)

    zu = BASE + '/files/' + zip_rel.lstrip('/')
    zr = requests.get(zu, timeout=300)
    zr.raise_for_status()
    zip_abs = os.path.join(OUT, 'paket.zip')
    with open(zip_abs, 'wb') as fh:
        fh.write(zr.content)

    bilder = {}
    with zipfile.ZipFile(zip_abs) as zf:
        namn = zf.namelist()
        print('ZIP:', namn)
        for n in namn:
            raw = zf.read(n)
            with open(os.path.join(OUT, n), 'wb') as fh:
                fh.write(raw)
            low = n.lower()
            if n.endswith('.pdf'):
                if 'planritning' in low:
                    bilder['planritning'] = _png(raw, os.path.join(OUT, 'bild_planritning'), dpi=120)
                elif 'fasad' in low:
                    bilder['fasad'] = _png(raw, os.path.join(OUT, 'bild_fasad'), dpi=120)
                elif 'situationsplan' in low:
                    bilder['situationsplan'] = _png(raw, os.path.join(OUT, 'bild_situationsplan'), dpi=120)

    med = os.path.join(OUT, 'sammanfattning.json')
    with open(med, 'w', encoding='utf-8') as fh:
        json.dump({
            'fastighet': 'TABY LAH\u00c4LL 12:9',
            'placement_lokal': [round(px, 2), round(py, 2)],
            'byggnad_langd_bredd_m': [round(langd, 2), round(bredd, 2)],
            'zip': zip_rel,
            'warnings': body.get('warnings'),
            'bilder': {k: ([os.path.relpath(p, ROOT) for p in v]
                            if isinstance(v, list) else os.path.relpath(v, ROOT))
                        for k, v in bilder.items()},
        }, fh, indent=2, ensure_ascii=False)
    print('OK', OUT)


if __name__ == '__main__':
    main()
