# -*- coding: utf-8 -*-
'''BNV 760: generera paketet igen for Lahall 12:9 med eldstaden
flyttad till 2,175 m fran nock (mitt mellan nock och langsida).
Ingen manuell skorstenshojd - regelmotorn far rakna.'''
import json
import os
import sys
import zipfile

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

BASE = os.environ.get('E2E_BASE', 'http://localhost:8000')
OUT = os.path.join(ROOT, 'output', 'exempelpaket_760')
os.makedirs(OUT, exist_ok=True)


def _pid(kat, varumarke, modell):
    r = requests.get(
        BASE + '/api/produkter/%s/modeller?varumarke=%s' % (kat, varumarke),
        timeout=60)
    r.raise_for_status()
    for m in r.json().get('modeller', []):
        if (m.get('visningsnamn') or m.get('modell') or '').strip() == modell:
            return m.get('produkt_id') or m.get('id')
    raise SystemExit('STOPP: saknar %s %s' % (varumarke, modell))


def main():
    med_fil = os.path.join(OUT, 'indata.json')
    with open(med_fil, encoding='utf-8') as fh:
        ind = json.load(fh)
    px, py = ind['ny_placement_lokal']
    print('Ny placement_lokal=(%.4f, %.4f)' % (px, py))
    print('cc skorsten-nock forvantat %.3f m' % ind['ny_obb']['cc_skorsten_nock_m'])

    eld_pid = _pid('eldstad', 'Contura', 'i8')
    sk_pid = _pid('skorsten', 'NVI', 'NVI 3000')
    print('eld_pid=%s sk_pid=%s' % (eld_pid, sk_pid))

    data = {
        'kommun_kod': '0160',
        'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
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
        print('HTTP', r.status_code, r.text[:1200])
        sys.exit(1)
    body = r.json()
    with open(os.path.join(OUT, 'svar.json'), 'w', encoding='utf-8') as fh:
        json.dump(body, fh, indent=2, ensure_ascii=False)
    zip_rel = body.get('zip')
    print('ZIP ur svaret:', zip_rel)
    warnings = body.get('warnings') or []
    print('warnings: %d' % len(warnings))
    for w in warnings:
        print(' -', w)

    zu = BASE + '/files/' + zip_rel.lstrip('/')
    zr = requests.get(zu, timeout=300)
    zr.raise_for_status()
    zip_abs = os.path.join(OUT, 'paket.zip')
    with open(zip_abs, 'wb') as fh:
        fh.write(zr.content)
    print('zip sparad: %s (%d bytes)' % (zip_abs, len(zr.content)))

    with zipfile.ZipFile(zip_abs) as zf:
        namn = zf.namelist()
        print('ZIP medlemmar:', namn)
        for n in namn:
            dest = os.path.join(OUT, n)
            os.makedirs(os.path.dirname(dest) or OUT, exist_ok=True)
            with open(dest, 'wb') as fh:
                fh.write(zf.read(n))

    print('OK')


if __name__ == '__main__':
    main()
