#!/usr/bin/env python3
'''Plottar LAHALL 12:9 polygon lokalt (north up) + OBB och visar
ostlig vs vastlig placering.'''
import os
import json
import requests
import matplotlib.pyplot as plt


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
    local_closed = local + [local[0]]
    bw = max(c[0] for c in local)
    bh = max(c[1] for c in local)

    fig, ax = plt.subplots(figsize=(8, 10))
    xs = [c[0] for c in local_closed]
    ys = [c[1] for c in local_closed]
    ax.plot(xs, ys, 'b-', linewidth=1.5)
    ax.fill(xs, ys, color='lightgrey', alpha=0.5)

    from shapely.geometry import Polygon
    pts = [[c[0], c[1]] for c in sw]
    poly = Polygon(pts)
    obb = poly.minimum_rotated_rectangle
    obb_coords = list(obb.exterior.coords)
    ox = [c[0] - minx for c in obb_coords]
    oy = [c[1] - miny for c in obb_coords]
    ax.plot(ox, oy, 'r--', linewidth=1)

    placeringar = [
        (bw - 0.6, bh / 2.0, 'oster', 'green'),
        (0.6, bh / 2.0, 'vaster', 'red'),
    ]
    for lx, ly, tag, col in placeringar:
        ax.plot(lx, ly, 'o', color=col, markersize=12)
        ax.annotate(tag, (lx, ly), xytext=(lx + 0.5, ly + 0.5),
                     fontsize=10)

    ax.annotate('N', xy=(bw + 1, bh - 1), fontsize=18, weight='bold')
    ax.annotate('O', xy=(bw + 1, bh / 2.0), fontsize=18, weight='bold')
    ax.annotate('S', xy=(bw + 1, 0.5), fontsize=18, weight='bold')
    ax.annotate('V', xy=(-2, bh / 2.0), fontsize=18, weight='bold')
    ax.set_aspect('equal')
    ax.set_title('LAHALL 12:9 (north up, local sweref-translated)')
    ax.grid(True, alpha=0.3)
    out = os.path.join(UT, 'polygon_karta.png')
    fig.savefig(out, dpi=120, bbox_inches='tight')
    print('saved', out)


if __name__ == '__main__':
    main()
