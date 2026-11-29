'''Simulera tva_narmasta_m lokalt for Lahall 12:9 polygonen for att hitta
en placement_x/placement_y dar de tva narmaste vaggarna ar 0,6-1,0 m
(matt som 'N,N m' avrundat nedat till decimeter, som planritningen visar).
Inga backend-anrop, bara shapely + startklart.rules.placering_zoner.'''
import os
import sys
import math

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from shapely.geometry import Polygon
from startklart.rules.placering_zoner import (
    tva_narmasta_m, auto_riktning_grad, pil_text_m, inre_poly,
    ELDSTAD_BREDD_M, ELDSTAD_DJUP_M,
)

_LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]

poly = Polygon(_LAHALL_SW)
minx, miny, _, _ = poly.bounds
inner = inre_poly(poly)
print('polygon bounds:', poly.bounds)
print('polygon width x height m:', poly.bounds[2] - minx,
      poly.bounds[3] - miny)

cand = []
for px_10 in range(5, 100):
    for py_10 in range(5, 140):
        px = px_10 / 10.0
        py = py_10 / 10.0
        cx = minx + px
        cy = miny + py
        if not poly.contains(__import__('shapely').geometry.Point(cx, cy)):
            continue
        rik = auto_riktning_grad(poly, cx, cy)
        near = tva_narmasta_m(poly, cx, cy, rik)
        if len(near) < 2:
            continue
        d1 = near[0][0]
        d2 = near[1][0]
        t1 = pil_text_m(d1)
        t2 = pil_text_m(d2)
        if t1 in ('0,6 m', '0,7 m', '0,8 m', '0,9 m', '1,0 m') and \
           t2 in ('0,6 m', '0,7 m', '0,8 m', '0,9 m', '1,0 m'):
            cand.append((px, py, d1, d2, t1, t2, rik))

print('kandidater:', len(cand))
for c in cand[:15]:
    print('px=%.1f py=%.1f d1=%.3f d2=%.3f %s / %s rik=%.1f' % (
        c[0], c[1], c[2], c[3], c[4], c[5], c[6]))

if cand:
    # valj den med maximal summa (vill ha visuellt rena runda matt, inte 0,0)
    best = max(cand, key=lambda c: (c[2] + c[3]))
    print('BAST: px=%.2f py=%.2f (center cx=%.2f cy=%.2f) d1=%.3f d2=%.3f %s / %s rik=%.1f' % (
        best[0], best[1], minx + best[0], miny + best[1],
        best[2], best[3], best[4], best[5], best[6]))
