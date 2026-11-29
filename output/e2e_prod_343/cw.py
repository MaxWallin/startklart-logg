import io
import json
import os
import sys
import zipfile

import requests
from shapely.geometry import Point, Polygon


BAS = 'https://startklart.ai'


def _klient():
    kod = open('lokal_hemligt/pilotkod_e2e.txt').read().strip()
    s = requests.Session()
    r = s.post(BAS + '/api/pilot/kod', json={'kod': kod}, timeout=15)
    r.raise_for_status()
    return s


def _byggnad(s, kommun_kod, trakt, block, enhet):
    r = s.post(BAS + '/fastighet/search',
               json={'kommun_kod': kommun_kod, 'trakt': trakt,
                     'block': block, 'enhet': enhet}, timeout=120)
    r.raise_for_status()
    data = r.json()
    byggnader = data.get('byggnader') or []
    pa = [b for b in byggnader if b.get('on_property') and 'coords_sweref' in b]
    pa.sort(key=lambda b: -b.get('area_kvm', 0))
    if not pa:
        return None, data
    coords = pa[0]['coords_sweref']
    poly = Polygon(coords)
    minx = min(p[0] for p in coords)
    miny = min(p[1] for p in coords)
    local = Polygon([(p[0] - minx, p[1] - miny) for p in coords])
    return local, data


def _ber_narvagg(local_poly):
    minx, miny, maxx, maxy = local_poly.bounds
    cx = (minx + maxx) / 2.0
    cy = (miny + maxy) / 2.0
    for dy in (0.2, 0.3, 0.5, 1.0):
        px, py = cx, miny + dy
        if local_poly.buffer(0.5).contains(Point(px, py)):
            return (px, py)
    return (cx, cy)


def _contura_i8():
    return {
        'produkt_id': '54a0db16-be2f-4c88-b88f-0d122c5ded0d',
        'tillverkare': 'Contura AB',
        'modell': 'i8',
        'typ': 'braskamin',
        'effekt_kw': '7.0',
        'rokror_diameter_mm': '150',
        'rokgas_temp_c': '389',
        'verkningsgrad': '0.77',
        'vikt_kg': '100',
    }


def _bygg_fd(kommun_kod, trakt, block, enhet, placement, extra):
    fd = {
        'kommun_kod': kommun_kod,
        'trakt': trakt,
        'block': block or '',
        'enhet': enhet,
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin',
        'rokkanal_typ': 'invandig',
        'byggnadstyp_etjanst': 'enbostadshus',
        'atgard': 'installation',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'placement_x': str(placement[0]),
        'placement_y': str(placement[1]),
    }
    fd.update(_contura_i8())
    fd.update(extra)
    return fd


def cw2_bd_eldstad_0160(s, ut_dir):
    poly, _ = _byggnad(s, '0160', 'LAHALL', '12', '9')
    px, py = _ber_narvagg(poly)
    fd = _bygg_fd('0160', 'LAHALL', '12', '9', (px, py), {
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
    })
    r = s.post(BAS + '/api/generate/eldstad', data=fd, timeout=180)
    print('CW2 eldstad 0160 status:', r.status_code)
    if r.status_code != 200:
        print('CW2 BODY:', r.text[:600])
        sys.exit(1)
    data = r.json()
    zip_href = data.get('zip') or data.get('zip_href')
    rz = s.get(BAS + '/files/' + zip_href, timeout=120)
    rz.raise_for_status()
    out_zip = os.path.join(ut_dir, 'paket_0160.zip')
    with open(out_zip, 'wb') as fh:
        fh.write(rz.content)
    print('CW2 zip bytes:', len(rz.content))
    zf = zipfile.ZipFile(io.BytesIO(rz.content))
    for n in zf.namelist():
        print('CW2 zip-fil:', n, zf.getinfo(n).file_size)


def cw3_fastighetssok(s):
    r1 = s.post(BAS + '/fastighet/search',
                json={'kommun_kod': '0188', 'trakt': 'UVEN',
                      'block': '', 'enhet': '3'}, timeout=120)
    print('CW3 0188 UVEN enhet=3 status:', r1.status_code)
    if r1.status_code == 200:
        d = r1.json()
        print('CW3 0188 UVEN trakt:', d.get('trakt'),
              'block:', d.get('block'), 'enhet:', d.get('enhet'))
    else:
        print('CW3 0188 BODY:', r1.text[:400])

    r2 = s.post(BAS + '/fastighet/search',
                json={'kommun_kod': '0160', 'trakt': 'LAHALL',
                      'block': '12', 'enhet': '9'}, timeout=120)
    print('CW3 0160 LAHALL 12:9 status:', r2.status_code)
    if r2.status_code == 200:
        d = r2.json()
        print('CW3 0160 LAHALL trakt:', d.get('trakt'),
              'block:', d.get('block'), 'enhet:', d.get('enhet'))
    else:
        print('CW3 0160 BODY:', r2.text[:400])


def cw3_faltordning_html():
    import re
    r = requests.get(BAS + '/', timeout=15)
    r.raise_for_status()
    html = r.text
    print('CW3 index.html bytes:', len(html))
    for s in ['Trakt', 'Enhet', 'Block']:
        positions = [m.start() for m in re.finditer(r'>' + s + r'<', html)]
        print('CW3 position', s, ':', positions[:8])


def main():
    ut_dir = 'output/e2e_prod_343'
    os.makedirs(ut_dir, exist_ok=True)
    cw3_faltordning_html()
    s = _klient()
    cw3_fastighetssok(s)
    cw2_bd_eldstad_0160(s, ut_dir)
    print('CW REQUESTS OK')


if __name__ == '__main__':
    main()
