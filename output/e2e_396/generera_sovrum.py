# -*- coding: utf-8 -*-
'''Session 396: Testa riktig generering via lokala routen.
0160 LAHALL 12:9, befintlig skorsten, overvaning Sovrum.
Verifiera 200, zip-fil, och Sovrum/SOVRUM i planritningens PDF-text.
'''
import io
import json
import os
import re
import sys
import zipfile

import requests

_URL = 'http://localhost:8000/api/generate/eldstad'
_OUT = os.path.dirname(os.path.abspath(__file__))


def _planritning_text(zip_bytes):
    import subprocess
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for name in zf.namelist():
            if '2_Planritning' in name:
                pdf_bytes = zf.read(name)
                tmp = os.path.join(_OUT, 'planritning.pdf')
                with open(tmp, 'wb') as f:
                    f.write(pdf_bytes)
                res = subprocess.run(
                    ['python3', '-c',
                     'from pdfminer.high_level import extract_text;'
                     'import sys; print(extract_text(sys.argv[1]))',
                     tmp], capture_output=True, text=True)
                return res.stdout
    return ''


def _main():
    data = {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin',
        'typ': 'braskamin',
        'produkt_id': '05d21eab-90d8-4105-ae9d-de054272cdef',
        'rokror_diameter_mm': 150,
        'antal_vaningar': 2,
        'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'Vardagsrum',
        'rum_overvaning': 'Sovrum',
        'rokkanal_typ': 'befintlig',
        'placement_x': 5.0,
        'placement_y': 4.0,
        'building_lat': 59.4458,
        'building_lon': 18.3178,
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'atgard': 'installation',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
    }
    r = requests.post(_URL, data=data, timeout=180)
    print('HTTP', r.status_code)
    if r.status_code != 200:
        print(r.text[:2000])
        sys.exit(1)
    body = r.json()
    print('JSON keys:', sorted(body.keys()))
    zip_rel = body.get('zip')
    if not zip_rel:
        print('zip saknas:', json.dumps(body)[:1000])
        sys.exit(1)
    url = 'http://localhost:8000/files/' + zip_rel
    zr = requests.get(url, timeout=120)
    print('ZIP HTTP', zr.status_code, 'bytes=', len(zr.content))
    assert zr.status_code == 200
    with open(os.path.join(_OUT, 'paket.zip'), 'wb') as f:
        f.write(zr.content)
    txt = _planritning_text(zr.content)
    with open(os.path.join(_OUT, 'planritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(txt)
    har = bool(re.search(r'(SOVRUM|Sovrum)', txt))
    print('SOVRUM i planritning:', har)
    if not har:
        print(txt[:3000])
        sys.exit(2)
    print('OK')


if __name__ == '__main__':
    _main()
