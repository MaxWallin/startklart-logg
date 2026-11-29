#!/usr/bin/env python3
'''Session 403: lokal generering 0160 LAHALL 12:9 Contura 510 Style invandig.'''
import os
import subprocess

import requests

BASE = 'http://localhost:8000'
OUT = 'output/e2e_403'


def _produkt_id():
    r = requests.get(
        BASE + '/api/produkter/eldstad/modeller?varumarke=Contura',
        timeout=60)
    r.raise_for_status()
    for m in r.json().get('modeller', []):
        if m.get('visningsnamn', '').strip() == '510 Style':
            return m.get('produkt_id') or m.get('id')
    raise SystemExit('STOPP: Contura 510 Style saknas')


def _placement(byggnader):
    on_prop = [b for b in byggnader if b.get('on_property')]
    if not on_prop:
        return None, None
    from shapely.geometry import Polygon
    biggest, area_max = None, 0.0
    for b in on_prop:
        co = b.get('coords_sweref') or []
        if len(co) < 3:
            continue
        po = Polygon(co)
        if not po.is_valid:
            po = po.buffer(0)
        if po.area > area_max:
            area_max, biggest = po.area, po
    if biggest is None:
        return None, None
    c = biggest.representative_point()
    minx, miny, _, _ = biggest.bounds
    return c.x - minx, c.y - miny


def _kor():
    os.makedirs(OUT, exist_ok=True)
    pid = _produkt_id()
    s = requests.post(BASE + '/fastighet/search', json={
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL',
        'block': '12', 'enhet': '9'}, timeout=180)
    s.raise_for_status()
    px, py = _placement(s.json().get('byggnader') or [])
    data = {
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL',
        'block': '12', 'enhet': '9', 'produkt_id': pid,
        'rokror_diameter_mm': '150', 'rokkanal_typ': 'invandig',
        'atgard': 'installation', 'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma', 'montor_namn': 'Test Mont\u00f6r',
        'montor_telefon': '070-000 00 00',
        'montor_epost': 'info@startklart.ai',
        'tilluftsintag_grannhus': 'Nej',
    }
    if px is not None:
        data['placement_x'] = str(px)
        data['placement_y'] = str(py)
    g = requests.post(BASE + '/api/generate/eldstad',
                      data=data, timeout=600)
    print('HTTP %d' % g.status_code)
    g.raise_for_status()
    r = g.json()
    print('run_id=%s' % r.get('run_id'))
    zip_rel = r.get('zip') or ''
    print('zip=%s' % zip_rel)
    if zip_rel:
        url = BASE + '/' + zip_rel.lstrip('/')
        zp = os.path.join(OUT, 'paket.zip')
        zr = requests.get(url, timeout=300)
        print('zip-download HTTP %d' % zr.status_code)
        if zr.status_code == 200:
            with open(zp, 'wb') as f:
                f.write(zr.content)
            res = subprocess.run(['unzip', '-l', zp],
                                 capture_output=True, text=True)
            print(res.stdout)


if __name__ == '__main__':
    _kor()
