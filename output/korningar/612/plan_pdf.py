# -*- coding: utf-8 -*-
'''Renderar planritning PDF (med norrpil) for bada fall.'''
import json
import os
import sys
sys.path.insert(0, '/Users/max/StartKlart')
import pymupdf
from shapely.geometry import Polygon
from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf)


def _rendera(poly_pts, eld_world, gen_world, fallnamn, utmapp):
    poly = Polygon(poly_pts)
    minx, miny, _, _ = poly.bounds
    eld = (eld_world[0] - minx, eld_world[1] - miny)
    gen = (gen_world[0] - minx, gen_world[1] - miny)
    pil_info = {}
    pdf_path = os.path.join(utmapp, 'plan_%s.pdf' % fallnamn)
    generate_planritning_inomhus_pdf(
        poly, object_pos_m=eld, skorsten_pos_m=gen,
        object_type='eldstad', antal_vaningar=1,
        eldstad_vaning='bottenvaning',
        trakt='LAHALL', block='12', enhet='9',
        output_path=pdf_path,
        skala=100, beteckning='T\u00e4by Lah\u00e4ll 12:9',
        rumsnamn='Vardagsrum',
        kommunnamn='T\u00e4by', _pil_info_out=pil_info,
        skorsten_bredd_m=0.42, auto_skala=True, tillat_a2=True)
    print('fallnamn=%s norrpil_vinkel=%s' % (
        fallnamn, pil_info.get('norrpil_vinkel_deg')))
    doc = pymupdf.open(pdf_path)
    sidor = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=120)
        p = os.path.join(utmapp, 'plan_%s_pdf_sida%d.png' % (fallnamn, i + 1))
        pix.save(p)
        sidor.append(p)
    doc.close()
    return pdf_path, sidor, pil_info


def main():
    hd = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(hd, 'lahall_poly.json'), 'r',
              encoding='utf-8') as f:
        data = json.load(f)
    pts = data['huvudbyggnad']['coords_sweref']
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    with open(os.path.join(hd, 'punkter.json'), 'r', encoding='utf-8') as f:
        p = json.load(f)
    so_world = tuple(p['so_world'])
    nv_world = tuple(p['nv_world'])
    utmapp = os.path.join(hd, 'bilder')
    a = _rendera(pts, so_world, nv_world, 'A_so_eld', utmapp)
    b = _rendera(pts, nv_world, so_world, 'B_nv_eld', utmapp)
    print('A:', a)
    print('B:', b)


if __name__ == '__main__':
    sys.exit(main())
