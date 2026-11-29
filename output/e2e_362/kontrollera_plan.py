#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 362 FI kontroller: inget overlapp mellan text bboxar;
eldstad/A/innervagg inom byggnad; ingen axlabel; titel finns.'''
import json
import os
import sys

import pymupdf
from shapely.geometry import Polygon as SP, Point, box as _box
from shapely.ops import unary_union

UT = os.path.dirname(os.path.abspath(__file__))

_FORBJUDET_PAR = [
    ('Innerv\u00e4gg inom 1 m', 'Ytterv\u00e4ggens insida'),
    ('Innerv\u00e4gg inom 1 m', 'Brandavst\u00e5nd 500'),
    ('A', 'VARDAGSRUM'),
]
_FORBJUDET_TEXT = ('meter (skala 1:100)',)
_PILAR = ('1,5 m', '0,3 m', '3,4 m', '3,8 m', '4,3 m')


def _bboxar(pdf_path):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    d = page.get_text('dict')
    ut = []
    for blk in d.get('blocks', []):
        for line in blk.get('lines', []):
            for sp in line.get('spans', []):
                t = sp.get('text', '').strip()
                if not t:
                    continue
                bb = sp.get('bbox')
                ut.append((t, tuple(bb)))
    return ut, page


def _overlap(a, b):
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    return not (ax1 <= bx0 or bx1 <= ax0 or ay1 <= by0 or by1 <= ay0)


def _traff(spans, substr):
    return [(t, bb) for t, bb in spans if substr in t]


def _ritade_polyg(page):
    paths = page.get_drawings()
    polys = []
    for pth in paths:
        pts = []
        for item in pth.get('items', []):
            op = item[0]
            if op in ('l', 'c', 're'):
                for p in item[1:]:
                    if hasattr(p, 'x'):
                        pts.append((p.x, p.y))
                    elif isinstance(p, (tuple, list)) and len(p) == 2:
                        pts.append((p[0], p[1]))
            elif op == 'm' and hasattr(item[1], 'x'):
                pts.append((item[1].x, item[1].y))
        if len(pts) >= 3:
            try:
                sp = SP(pts).buffer(0)
                if sp.is_valid and not sp.is_empty:
                    polys.append(sp)
            except Exception:
                pass
    return polys


def _bygg_yttre_polyg(page):
    polys = _ritade_polyg(page)
    polys.sort(key=lambda p: -p.area)
    stora = [p for p in polys if p.area > (max(p.area for p in polys) * 0.3)]
    return unary_union(stora) if stora else (polys[0] if polys else None)


def kolla(pdf_path):
    print('==', os.path.basename(pdf_path), '==')
    spans, page = _bboxar(pdf_path)
    for text in _FORBJUDET_TEXT:
        traff = _traff(spans, text)
        if traff:
            print('  AXLABEL kvar:', traff)
    titel = _traff(spans, 'Planritning')
    print('  titel:', bool(titel))
    inner_rad = _traff(spans, 'Innerv\u00e4gg inom 1 m')
    print('  innervaggrad:', bool(inner_rad))
    for a_sub, b_sub in _FORBJUDET_PAR:
        aa = _traff(spans, a_sub)
        bb_ = _traff(spans, b_sub)
        for ta, ba in aa:
            for tb, bbox in bb_:
                if ta == tb:
                    continue
                if _overlap(ba, bbox):
                    print('  OVERLAPP:', (ta, ba), 'vs', (tb, bbox))
    pil_bboxar = []
    for p in _PILAR:
        for t, bb in _traff(spans, p):
            pil_bboxar.append((t, bb))
    for i, (ta, ba) in enumerate(pil_bboxar):
        for tb, bbox in pil_bboxar[i + 1:]:
            if _overlap(ba, bbox):
                print('  PIL-OVERLAPP:', (ta, ba), 'vs', (tb, bbox))
    yttre = _bygg_yttre_polyg(page)
    if yttre is None:
        print('  INGEN byggnadspoly hittad')
        return
    print('  byggnadspoly area:', round(yttre.area, 1))
    print('  OK')


if __name__ == '__main__':
    for n in ('plan_0160_vast.pdf', 'plan_0160_mitt.pdf', 'plan_0117_mitt.pdf'):
        kolla(os.path.join(UT, n))
