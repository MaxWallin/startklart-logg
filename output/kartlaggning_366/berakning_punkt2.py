'''Beraknar for samma 365-placeringar som sess 365 steg3_dra:
- raden `Yttervagg inom 1 m: bakom X cm; vanster X cm` (JS: Math.round(d_sidomitt * 100))
- pilen 'N,N m' (Python: pil_text_m via tva_narmasta_m, mater fran hornpunkt)
visar siffrorna sida vid sida.'''
import math
from shapely.geometry import Polygon as _Poly

from startklart.rules.placering_zoner import (
    tre_avstand_m, tva_narmasta_m, pil_text_m, auto_riktning_grad,
    klampa_till_inre, inre_poly)

LAHALL = [(0.0, 0.0), (10.6, 0.0), (10.6, 13.7), (0.0, 13.7)]
poly = _Poly(LAHALL)

def _radtext(d):
    return int(round(d * 100))

print('=== Lahall rektangel 10,6 x 13,7 ===')
inner = inre_poly(poly)
ix, iy = inner.exterior.xy
inner_minx = min(ix)
inner_maxx = max(ix)
inner_miny = min(iy)
inner_maxy = max(iy)
print('inre polygon bounds: x=[%.3f,%.3f] y=[%.3f,%.3f]'
      % (inner_minx, inner_maxx, inner_miny, inner_maxy))

print('')
print('--- Fall A: snappad mot ovre vanstra hornet (steg3_dra_iphone i 365) ---')
rg = auto_riktning_grad(poly, 1.0, 12.5)
cx, cy, _ = klampa_till_inre(poly, 1.0, 12.5, rg)
print('rg-auto=%.1f cx,cy after klamp=(%.3f, %.3f)' % (rg, cx, cy))
rg = auto_riktning_grad(poly, cx, cy)
cx, cy, _ = klampa_till_inre(poly, cx, cy, rg)
print('rg-auto2=%.1f cx,cy after klamp2=(%.3f, %.3f)' % (rg, cx, cy))
avst = tre_avstand_m(poly, cx, cy, rg)
print('tre_avstand (sidomitt): bak=%.3f vanster=%.3f hoger=%.3f'
      % tuple(0 if v is None else v for v in avst))
narm = tva_narmasta_m(poly, cx, cy, rg)
print('tva_narmasta (hornpunkt): %s' % narm)
for d, fx, fy, sx, sy in narm:
    print('   pil=%s (floor-dm), kand-cm=%d, diff=%s'
          % (pil_text_m(d), _radtext(d), '-'))

print('')
print('--- Fall B: pres_steg3_placering (centrum, pil 0,6 m) ---')
cx, cy = 1.5, 6.85
rg = auto_riktning_grad(poly, cx, cy)
print('cx,cy=%.3f,%.3f rg-auto=%.1f' % (cx, cy, rg))
avst = tre_avstand_m(poly, cx, cy, rg)
print('tre_avstand (sidomitt): bak=%.3f vanster=%.3f hoger=%.3f'
      % tuple(0 if v is None else v for v in avst))
narm = tva_narmasta_m(poly, cx, cy, rg)
for d, fx, fy, sx, sy in narm:
    print('   pil=%s (floor-dm), kand-cm=%d'
          % (pil_text_m(d), _radtext(d)))

print('')
print('--- Fall C: avrundning rundat tal (0.65) ---')
print('   pil_text_m(0.650)=%s' % pil_text_m(0.650))
print('   pil_text_m(0.665)=%s' % pil_text_m(0.665))
print('   pil_text_m(0.700)=%s' % pil_text_m(0.700))
print('   round(0.665*100)=%d' % round(0.665 * 100))
print('   round(0.055*100)=%d' % round(0.055 * 100))
print('   round(0.285*100)=%d' % round(0.285 * 100))
