import os
import sys
import zipfile
import urllib.parse
import urllib.request

import requests


DOP = '/Users/max/StartKlart/inbox/e2e/taby_0160/prestandadeklaration_eldstad.pdf'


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
        'placement_x': '2.0',
        'placement_y': '2.0',
        'building_lat': '59.5',
        'building_lon': '18.0',
    }
    with open(DOP, 'rb') as fh:
        files = {'dop_eldstad': ('prestandadeklaration_eldstad.pdf', fh, 'application/pdf')}
        r = requests.post('http://127.0.0.1:8000/api/generate/eldstad',
                          data=data, files=files, timeout=180)
    print('status:', r.status_code)
    if r.status_code != 200:
        print('body:', r.text[:3000])
        sys.exit(2)
    body = r.json()
    print('zip:', body.get('zip'))
    print('zip_filer:', body.get('zip_filer'))
    zpath = os.path.join('/Users/max/StartKlart/startklart/output', body['zip'])
    if not os.path.isfile(zpath):
        zpath = os.path.join('/Users/max/StartKlart/output', body['zip'])
    print('zip_path:', zpath, 'finns:', os.path.isfile(zpath))
    with zipfile.ZipFile(zpath) as z:
        namn = z.namelist()
        print('innehall:', namn)
        kp = [n for n in namn if 'kontrollplan' in n.lower()]
        print('kontrollplan:', kp)
        assert kp, 'kontrollplan saknas i zip'
        z.extract(kp[0], '/Users/max/StartKlart/output/e2e_406/')


if __name__ == '__main__':
    main()
