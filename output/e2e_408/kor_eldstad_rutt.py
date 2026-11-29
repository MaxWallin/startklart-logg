import json
import os
import sys
import zipfile

import requests


DOP = '/Users/max/StartKlart/inbox/e2e/taby_0160/prestandadeklaration_eldstad.pdf'
OUT = '/Users/max/StartKlart/output/e2e_408'

PX = 2.0
PY = 2.0


def main():
    data = {
        'kommun_kod': '0160',
        'trakt': 'LAHALL',
        'block': '12',
        'enhet': '9',
        'arendetyp': 'eldstad_nyinstallation',
        'eldstad_tillverkare': 'Contura',
        'eldstad_modell': '510 Style',
        'tillverkare': 'Contura',
        'modell': '510 Style',
        'rokkanal_typ': 'befintlig',
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'typ': 'braskamin',
        'effekt_kw': '7',
        'rokror_diameter_mm': '150',
        'rokgas_temp_c': '260',
        'verkningsgrad': '80',
        'vikt_kg': '150',
        'montor_firma': 'AVX Test',
        'montor_namn': 'Test',
        'montor_telefon': '070-0000000',
        'montor_epost': 'test@example.com',
        'placement_x': str(PX),
        'placement_y': str(PY),
        'building_lat': '59.5',
        'building_lon': '18.0',
        'takform': 'sadeltak',
        'vagghojd_m': '2,75',
        'nockhojd_m': '4,92',
    }
    with open(DOP, 'rb') as fh:
        files = {'dop_eldstad': ('prestandadeklaration_eldstad.pdf', fh,
                                   'application/pdf')}
        r = requests.post('http://127.0.0.1:8000/api/generate/eldstad',
                          data=data, files=files, timeout=180)
    print('status:', r.status_code)
    if r.status_code != 200:
        print('body:', r.text[:3000])
        sys.exit(2)
    body = r.json()
    print('warnings:', body.get('warnings'))
    zrel = body['zip']
    for root in ('/Users/max/StartKlart/startklart/output',
                   '/Users/max/StartKlart/output'):
        zpath = os.path.join(root, zrel)
        if os.path.isfile(zpath):
            break
    print('zip:', zpath)
    with zipfile.ZipFile(zpath) as z:
        namn = z.namelist()
        print('innehall:', namn)
        for n in namn:
            if n.lower().endswith('.pdf'):
                z.extract(n, OUT)
    pdfs_dir = os.path.join(OUT, os.path.dirname(namn[0]))
    import pymupdf
    renders = {
        'fasadritning': '3_Fasadritning.pdf',
        'kontrollplan': '5_Kontrollplan.pdf',
    }
    for key, pdf_name in renders.items():
        p = os.path.join(pdfs_dir, pdf_name)
        if not os.path.isfile(p):
            print('saknar:', p)
            continue
        d = pymupdf.open(p)
        page = d[0]
        pix = page.get_pixmap(matrix=pymupdf.Matrix(150 / 72.0, 150 / 72.0))
        out = os.path.join(OUT, key + '.png')
        pix.save(out)
        print('rendered:', out)
    with open(os.path.join(OUT, 'meta_resp.json'), 'w', encoding='utf-8') as f:
        json.dump(body, f, indent=2, ensure_ascii=False)


if __name__ == '__main__':
    main()
