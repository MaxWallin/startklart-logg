#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
751 - Generera exempelpaket per Fas B-kommun.

Lanar pilotklart.py:s metod (TestClient + mock LM). Fastighet:
LAHALL 12:9 (Max hus i Taby) - samma som Ostersundspaketet 2026-11-24.
Produkter: Contura 510 Style, invandig rokkanal.
LM mockas i alla fall, sa kommun_kod + fastighet kombineras utan att LM
slaa upp fastigheten pa riktigt.

Resultat sparas i output/korningar/751/<kod>/
"""
import csv
import io
import os
import shutil
import sys
import zipfile
from pathlib import Path
from unittest.mock import patch

_REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(_REPO))

from scripts.pilotklart import _setup_lm, _bygg_minimal_pdf  # noqa

FAS_B = ['0184', '0380', '0183', '0139', '0187', '0191', '0114']
UT = _REPO / 'output' / 'korningar' / '751'
FAKE_PDF = _bygg_minimal_pdf()


def kor_kommun(kod: str) -> dict:
    os.environ.setdefault('LM_CLIENT_ID', 'dummy')
    os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
    os.environ.setdefault('STORAGE_BACKEND', 'local')
    os.environ.setdefault('MEJL_TRANSPORT', 'mock')

    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from startklart.routes.eldstad import router, _etjanst_mapp_cache

    _etjanst_mapp_cache.clear()
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app, raise_server_exceptions=False)

    form = {
        'kommun_kod': kod,
        'trakt': 'LAHALL',
        'block': '12',
        'enhet': '9',
        'tillverkare': 'Contura',
        'modell': '510 Style',
        'effekt_kw': '6.0',
        'rokgas_temp_c': '220',
        'verkningsgrad': '0.80',
        'vikt_kg': '120.0',
        'rokkanal_typ': 'invandig',
        'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'placement_x': '10.0',
        'placement_y': '10.0',
    }
    files = [
        ('dop_eldstad', ('dop.pdf', FAKE_PDF, 'application/pdf')),
        ('fasadritning', ('fasad.pdf', FAKE_PDF, 'application/pdf')),
    ]
    mod = 'startklart.routes.eldstad'
    with patch('%s.lm' % mod) as mock_lm, \
         patch('%s.fetch_ortofoto' % mod, return_value=(None, None, None)), \
         patch('%s.fetch_vagar' % mod, return_value=[]):
        _setup_lm(mock_lm)
        resp = client.post('/api/generate/eldstad', data=form, files=files)

    return {'status': resp.status_code, 'body': resp.json() if resp.status_code == 200 else {}}


def extrahera_zip(kod: str, data: dict) -> list:
    from startklart.deps import OUTPUT_DIR
    zip_rel = data.get('zip')
    if not zip_rel:
        return []
    zip_abs = os.path.join(OUTPUT_DIR, zip_rel)
    ut = UT / kod
    ut.mkdir(parents=True, exist_ok=True)
    namnlist = []
    with zipfile.ZipFile(zip_abs) as zf:
        for namn in zf.namelist():
            innehall = zf.read(namn)
            dest = ut / namn
            dest.write_bytes(innehall)
            namnlist.append((namn, len(innehall)))
    return namnlist


def pdf_text(fp: Path) -> str:
    import pypdf
    reader = pypdf.PdfReader(str(fp))
    out = []
    for sida in reader.pages:
        try:
            out.append(sida.extract_text() or '')
        except Exception:
            out.append('')
    return '\n'.join(out)


def sok_namn_adress(kod: str, namnlist: list) -> list:
    """Letar efter agarnamn eller adresser i PDF-text. Returnerar tr\u00e4ffar."""
    forbjudet = [
        'Max', 'Nilsson', 'Lahall', 'LAHALL', 'Lahallsvagen',
        'Taby', 'T\u00e4by',
    ]
    lower = ['max', 'nilsson', 'lahall', 'taby', 't\u00e4by']
    traffar = []
    for (namn, _) in namnlist:
        if not namn.endswith('.pdf'):
            continue
        fp = UT / kod / namn
        try:
            text = pdf_text(fp)
        except Exception as e:
            traffar.append('%s: kunde ej lasa (%s)' % (namn, e))
            continue
        for ord_sok in lower:
            if ord_sok in text.lower():
                traffar.append('%s: innehaller "%s"' % (namn, ord_sok))
    return traffar


def huvudrad(kod: str, profil: dict, namnlist: list, status: int, saknas: list):
    tot = sum(sz for _, sz in namnlist)
    namn = profil.get('namn', kod)
    rad = ['', '=== %s %s ===' % (kod, namn), 'HTTP: %d' % status]
    for n, sz in namnlist:
        rad.append('  %s  %d bytes' % (n, sz))
    rad.append('Total: %d bytes (%.2f MB)' % (tot, tot / 1024 / 1024))
    if saknas:
        rad.append('Saknade bilagor (kommunkrav ej uppfyllda):')
        for s in saknas:
            rad.append('  - %s' % s)
    return '\n'.join(rad)


def saknade_bilagor(kod: str, profil: dict, namnlist: list) -> list:
    """Jamfor kommunens kravs-faelt mot zip-innehall."""
    namnlist_lower = [n.lower() for (n, _) in namnlist]

    def finns(nyckelord):
        return any(nyckelord in n for n in namnlist_lower)

    saknas = []
    bilagor = (profil.get('eldstad') or {}).get('bilagor') or {}
    for f in bilagor.get('falt', []):
        if f.get('lage') not in ('kravs', 'kravs_om_ny_skorsten'):
            continue
        fid = f.get('id', '')
        etikett = f.get('etikett', fid)
        if fid == 'situationsplan' and not finns('situationsplan'):
            saknas.append('%s (id=%s)' % (etikett, fid))
        elif fid == 'planritning' and not finns('planritning'):
            saknas.append('%s (id=%s)' % (etikett, fid))
        elif fid == 'fasadritning' and not finns('fasad'):
            saknas.append('%s (id=%s)' % (etikett, fid))
        elif fid == 'sektionsritning' and not finns('sektion'):
            saknas.append('%s (id=%s)' % (etikett, fid))
        elif fid == 'kontrollplan' and not finns('kontrollplan'):
            saknas.append('%s (id=%s)' % (etikett, fid))
        elif fid == 'prestandadeklaration' and not finns('prestanda'):
            saknas.append('%s (id=%s)' % (etikett, fid))
    return saknas


def main():
    import json
    from startklart.kommuner.profil import las_profil

    log_lines = []
    log_lines.append('Generering 751 - exempelpaket per Fas B-kommun')
    log_lines.append('Fastighet: LAHALL 12:9 (mock LM); Produkt: Contura 510 Style')
    log_lines.append('')

    for kod in FAS_B:
        try:
            res = kor_kommun(kod)
        except Exception as e:
            log_lines.append('%s: FEL %s' % (kod, e))
            continue
        status = res['status']
        body = res['body']
        if status != 200:
            log_lines.append('%s: HTTP %d  -  %s' % (kod, status, body))
            continue
        namnlist = extrahera_zip(kod, body)
        profil = las_profil(kod)
        saknas = saknade_bilagor(kod, profil, namnlist)
        log_lines.append(huvudrad(kod, profil, namnlist, status, saknas))
        traffar = sok_namn_adress(kod, namnlist)
        if traffar:
            log_lines.append('PDF-s\u00f6kning efter namn/adress:')
            for t in traffar:
                log_lines.append('  %s' % t)
        else:
            log_lines.append('PDF-s\u00f6kning: inga tr\u00e4ffar f\u00f6r namn/adress')

    log = '\n'.join(log_lines) + '\n'
    (UT / 'generering.log').write_text(log, encoding='utf-8')
    print(log)


if __name__ == '__main__':
    main()
