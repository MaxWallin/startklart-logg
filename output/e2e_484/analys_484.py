#!/usr/bin/env python3
'''Session 484: analys av LAHALL 12:9. Hamtar polygon, berak OBB,
provar flera klick-placeringar och loggar meta + skorstenens sida.'''
import os
import json
import requests


BAS = 'http://127.0.0.1:8000'
UT = os.path.dirname(os.path.abspath(__file__))
HEMLIGT = os.path.abspath(
    os.path.join(UT, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt'))


def session():
    s = requests.Session()
    with open(HEMLIGT, 'r', encoding='utf-8') as f:
        k = f.read().strip()
    s.post(BAS + '/api/pilot/kod', json={'kod': k}, timeout=30)
    return s


def main():
    s = session()
    r = s.post(BAS + '/fastighet/search',
                json={'trakt': 'LAH\u00c4LL', 'block': '12',
                      'enhet': '9', 'kommun_kod': '0160'}, timeout=120)
    fast = r.json()
    on = [b for b in fast['byggnader'] if b.get('on_property')]
    on.sort(key=lambda b: -b.get('area_kvm', 0))
    bygg = on[0]
    sw = bygg['coords_sweref']
    minx = min(c[0] for c in sw)
    miny = min(c[1] for c in sw)
    local = [[c[0] - minx, c[1] - miny] for c in sw]
    bw = max(c[0] for c in local)
    bh = max(c[1] for c in local)
    pts = [[c[0], c[1]] for c in sw]

    from shapely.geometry import Polygon
    poly = Polygon(pts)
    obb = poly.minimum_rotated_rectangle
    obb_coords = list(obb.exterior.coords)[:-1]
    print('OBB hornpunkter (sweref):')
    for c in obb_coords:
        print('  (%.2f, %.2f) local=(%.2f, %.2f)' %
              (c[0], c[1], c[0] - minx, c[1] - miny))
    print('polygon bounds (sweref): %s' % str(poly.bounds))
    print('polygon area = %.2f, obb area = %.2f' %
          (poly.area, obb.area))

    from startklart.generators.fasad_geometri import (
        byggnad_matt, narmaste_vagg, wall_info)
    langd, bredd, vinkel = byggnad_matt(poly)
    print('OBB langd=%.2f, bredd=%.2f, vinkel(grader)=%.1f' %
          (langd, bredd, vinkel))
    walls = wall_info(poly)
    for namn, w in walls.items():
        print('  %s: normal=(%.3f, %.3f), vaderstreck=%s' %
              (namn, w['normal'][0], w['normal'][1], w['vaderstreck']))

    for (lx, ly, tag) in [
        (7.3, 6.84, 'oster_mitten_inom'),
        (7.8, 6.84, 'oster_narmast_vaggen'),
        (6.0, 10.0, 'oster_norra_kvart'),
        (6.0, 3.0, 'oster_sodra_kvart'),
        (8.0, 2.5, 'sodra_ost_hornet_inom'),
        (3.0, 11.0, 'norra_vast_hornet_inom'),
        (2.0, 6.84, 'vaster_mitten_inom'),
        (5.0, 7.0, 'mitten_mitten'),
    ]:
        wx = minx + lx
        wy = miny + ly
        narm = narmaste_vagg(poly, (wx, wy))
        print('\n%s: local=(%.2f, %.2f) world=(%.2f, %.2f) -> narmaste=%s (%s)' %
              (tag, lx, ly, wx, wy, narm, walls[narm]['vaderstreck']))


if __name__ == '__main__':
    import sys
    sys.path.insert(0, os.path.abspath(os.path.join(UT, '..', '..')))
    main()
