#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 203 IK: mater tiden for POST /api/generate/eldstad for 0160 med
samma giltiga body som e2e_prod.py (via e2e_104_prod_fem byggdata). En rad
med tag + ms + status.'''
import os
import sys
import time
import requests

BASE = os.environ.get('E2E_BASE', 'https://startklart.ai')


def _produkt_id():
    r = requests.get(BASE + '/api/produkter/eldstad/modeller?varumarke=Contura',
                     timeout=60)
    r.raise_for_status()
    for m in r.json().get('modeller', []):
        if m.get('visningsnamn', '').strip() == 'i8':
            return m.get('produkt_id') or m.get('id')
    raise SystemExit('STOPP: Contura i8 saknas')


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


def _data(kod, info, produkt_id, place_x, place_y):
    d = {
        'kommun_kod': kod,
        'trakt': info['trakt'], 'block': info['block'],
        'enhet': info['enhet'],
        'produkt_id': produkt_id,
        'rokror_diameter_mm': '150',
        'rokkanal_typ': 'invandig', 'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma', 'montor_namn': 'Test Mont\u00f6r',
        'montor_telefon': '070-000 00 00',
        'montor_epost': 'info@startklart.ai',
        'tilluftsintag_grannhus': 'Nej',
    }
    if place_x is not None:
        d['placement_x'] = str(place_x)
        d['placement_y'] = str(place_y)
    return d


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else 'MATN'
    info = {'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9'}
    produkt_id = _produkt_id()
    s = requests.post(BASE + '/fastighet/search', json={
        'kommun_kod': '0160', 'trakt': info['trakt'],
        'block': info['block'], 'enhet': info['enhet']}, timeout=180)
    s.raise_for_status()
    px, py = _placement(s.json().get('byggnader') or [])
    body = _data('0160', info, produkt_id, px, py)
    t0 = time.perf_counter()
    g = requests.post(BASE + '/api/generate/eldstad', data=body, timeout=600)
    ms = int((time.perf_counter() - t0) * 1000)
    print('%s status=%d ms=%d' % (tag, g.status_code, ms))


if __name__ == '__main__':
    main()
