#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 495: reproducera cc-avstand skillnad mellan fasad_forhandsvisning
och fasadritningen i /api/generate/eldstad.

Samma polygon, samma placering, men /api/generate/eldstad klampar placering
mot inre linjen (INRE_LINJE_M=0,3 m + halva eldstadens bredd) innan
_bygg_fasad_dict ropas; fasad_forhandsvisning gor det inte.
'''
import json
import os
import sys

HAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, HAR)

from shapely.affinity import translate as _translate
from shapely.geometry import Point, Polygon

from startklart.generators.fasad_geometri import byggnad_matt
from startklart.generators.fasadritning import rita_fasadritning
from startklart.routes.eldstad import _bygg_fasad_dict
from startklart.rules.placering_zoner import (
    INRE_LINJE_M, auto_riktning_grad, klampa_till_inre)


LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]


def _hitta_placering_ostligast(poly):
    '''Picka ostligast inre punkt pa polygonen i polygon-bound-lokala koord.
    Samma metod som e2e_prod_494:klicka_canvas_oster (grov sokning).'''
    minx, miny, maxx, maxy = poly.bounds
    bw = maxx - minx
    bh = maxy - miny
    steps = 60
    best = None
    for j in range(1, steps):
        for i in range(1, steps):
            lx = bw * i / steps
            ly = bh * j / steps
            px = minx + lx
            py = miny + ly
            if poly.covers(Point(px, py)):
                if best is None or lx > best[0]:
                    best = (lx, ly)
    return best


def _rita_med(d_mod, tag):
    _, _, meta = rita_fasadritning(d_mod)
    return {
        'tag': tag,
        'skorsten_x_m': meta.get('skorsten_x_m'),
        'skorsten_y_m': meta.get('skorsten_y_m'),
        'avstand_cc_nock_m': meta.get('avstand_cc_nock_m'),
        'genomforing_x_m': meta.get('genomforing_x_m'),
        'genomforing_y_m': meta.get('genomforing_y_m'),
        'genomforing_orsak': meta.get('genomforing_orsak'),
        'a_punkt_m': meta.get('a_punkt_m'),
        'nvi_fall': meta.get('nvi_fall'),
    }


def kor():
    poly = Polygon(LAHALL_SW)
    bl, bb, _ = byggnad_matt(poly)
    print('=== byggnad_matt ===')
    print('langd_m=%.2f bredd_m=%.2f' % (bl, bb))

    placement = _hitta_placering_ostligast(poly)
    print('UI placement (ostligast inre punkt, polygon-bound-lokalt) = '
          '(%.3f, %.3f)' % placement)

    # ---------- UI-vag (fasad_forhandsvisning) ----------
    d_ui = _bygg_fasad_dict(
        poly, placement[0], placement[1], 'Taby', 'LAHALL 12:9',
        'invandig', 'sadeltak', 2.7, 27.0, None, None, None)
    d_ui['_forhandsvisning'] = True
    print('\n=== fasad_forhandsvisning: _bygg_fasad_dict indata ===')
    for k in ('langd_m', 'bredd_m', 'skorsten_x_m', 'skorsten_y_m'):
        print('  %s=%r' % (k, d_ui.get(k)))
    import copy
    ui = _rita_med(copy.deepcopy(d_ui), 'ui')

    # ---------- PDF-vag (/api/generate/eldstad) ----------
    # Flytta placering mot inre linjen som routes/eldstad.py:840-858
    local_poly = _translate(poly, xoff=-poly.bounds[0], yoff=-poly.bounds[1])
    rg = auto_riktning_grad(local_poly, placement[0], placement[1])
    nx, ny, klampad = klampa_till_inre(local_poly, placement[0], placement[1],
                                        riktning_grad=rg)
    print('\n=== /api/generate/eldstad: klampa_till_inre ===')
    print('  fore:  (%.3f, %.3f)' % placement)
    print('  efter: (%.3f, %.3f)' % (nx, ny))
    print('  klampad=%r  riktning_grad=%r  INRE_LINJE_M=%r'
          % (klampad, rg, INRE_LINJE_M))
    print('  delta_x=%.3f  delta_y=%.3f'
          % (nx - placement[0], ny - placement[1]))

    d_pdf = _bygg_fasad_dict(
        poly, nx, ny, 'Taby', 'LAHALL 12:9', 'invandig', 'sadeltak',
        2.7, 27.0, None, None, None)
    print('\n=== /api/generate/eldstad: _bygg_fasad_dict indata (klampad) ==='
          )
    for k in ('langd_m', 'bredd_m', 'skorsten_x_m', 'skorsten_y_m'):
        print('  %s=%r' % (k, d_pdf.get(k)))
    pdf = _rita_med(copy.deepcopy(d_pdf), 'pdf')

    print('\n=== meta: forhandsvisning (UI) ===')
    print(json.dumps(ui, indent=2, ensure_ascii=False))
    print('\n=== meta: /api/generate/eldstad (PDF) ===')
    print(json.dumps(pdf, indent=2, ensure_ascii=False))

    cc_ui = ui['avstand_cc_nock_m']
    cc_pdf = pdf['avstand_cc_nock_m']
    print('\n=== jamforelse ===')
    print('cc_ui (fasad_forhandsvisning) = %r m' % cc_ui)
    print('cc_pdf (/api/generate/eldstad) = %r m' % cc_pdf)
    if cc_ui is not None and cc_pdf is not None:
        print('skillnad: %.2f m' % (cc_ui - cc_pdf))

    ut = {
        'indata': {
            'byggnad_langd_m': bl, 'byggnad_bredd_m': bb,
            'placement_ui': list(placement),
            'placement_pdf': [nx, ny],
            'klampad': klampad,
            'INRE_LINJE_M': INRE_LINJE_M,
        },
        'forhandsvisning': ui,
        'pdf': pdf,
    }
    with open(os.path.join(os.path.dirname(__file__), 'resultat.json'),
              'w', encoding='utf-8') as fh:
        json.dump(ut, fh, indent=2, ensure_ascii=False)
    print('\nSKRIVET till resultat.json')


if __name__ == '__main__':
    kor()
