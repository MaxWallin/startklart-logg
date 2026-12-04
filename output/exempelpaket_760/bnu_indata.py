# -*- coding: utf-8 -*-
'''BNU 760: lasa indata for Lahall 12:9 ur produktionsendpoints och
skriva ut byggnadens matt + beraknad nyplacering.'''
import json
import math
import os
import sys

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

BASE = os.environ.get('E2E_BASE', 'http://localhost:8000')


def hamta_poly():
    r = requests.post(BASE + '/fastighet/search', json={
        'kommun_kod': '0160', 'trakt': 'LAHALL',
        'block': '12', 'enhet': '9'}, timeout=180)
    r.raise_for_status()
    bs = r.json().get('byggnader') or []
    from shapely.geometry import Polygon
    biggest, area = None, 0.0
    for b in bs:
        if not b.get('on_property'):
            continue
        co = b.get('coords_sweref') or []
        if len(co) < 3:
            continue
        po = Polygon(co)
        if not po.is_valid:
            po = po.buffer(0)
        if po.area > area:
            area, biggest = po.area, po
    return biggest


def main():
    from startklart.generators.fasad_geometri import byggnad_matt, _hornpunkter, _riktningar, _origin
    poly = hamta_poly()
    langd, bredd, vinkel = byggnad_matt(poly)
    bounds = poly.bounds
    print('langd=%.2f m bredd=%.2f m obb_vinkel=%.1f grad' % (langd, bredd, vinkel))
    print('bounds (SWEREF99 TM) minx=%.2f miny=%.2f maxx=%.2f maxy=%.2f'
          % bounds)

    corners = _hornpunkter(poly)
    lang, kort = _riktningar(corners)
    ox, oy = _origin(corners, (lang[0], lang[1]), (kort[0], kort[1]))
    print('OBB origin=(%.2f, %.2f) lang_dir=(%.4f, %.4f) kort_dir=(%.4f, %.4f)'
          % (ox, oy, lang[0], lang[1], kort[0], kort[1]))

    sxm_new = langd / 2.0
    sym_new = bredd / 4.0

    wx = ox + sxm_new * lang[0] + sym_new * kort[0]
    wy = ox + sxm_new * lang[1] + sym_new * kort[1]
    wy_corr = oy + sxm_new * lang[1] + sym_new * kort[1]
    wx_corr = ox + sxm_new * lang[0] + sym_new * kort[0]

    px = wx_corr - bounds[0]
    py = wy_corr - bounds[1]

    print('Ny OBB-koord: sxm=%.2f (langd/2)  sym=%.2f (bredd/4 = mitt mellan nock och langsida)'
          % (sxm_new, sym_new))
    print('Ny varldskoord: wx=%.2f wy=%.2f' % (wx_corr, wy_corr))
    print('Ny placement_x=%.4f placement_y=%.4f (lokalt mot bounds min)'
          % (px, py))

    rapport = {
        'fastighet': 'TABY LAHALL 12:9',
        'kommun_kod': '0160',
        'byggnad_langd_bredd_m': [round(langd, 2), round(bredd, 2)],
        'obb_vinkel_grad': round(vinkel, 1),
        'obb_origin_sweref': [round(ox, 2), round(oy, 2)],
        'lang_dir_enhet': [round(lang[0], 6), round(lang[1], 6)],
        'kort_dir_enhet': [round(kort[0], 6), round(kort[1], 6)],
        'bounds_sweref': [round(bounds[0], 2), round(bounds[1], 2),
                          round(bounds[2], 2), round(bounds[3], 2)],
        'gammal_placement_lokal': [5.31, 6.84],
        'ny_placement_lokal': [round(px, 4), round(py, 4)],
        'ny_obb': {'sxm_langd_mitt_m': round(sxm_new, 4),
                    'sym_fran_langsida_m': round(sym_new, 4),
                    'cc_skorsten_nock_m': round(bredd / 2.0 - sym_new, 4)},
        'indata_11_23': {
            'vagghojd_m': 2.6,
            'taklutning_grader': 27.0,
            'takform': 'sadeltak',
            'eldstad': 'Contura i8',
            'skorsten': 'NVI 3000',
            'rokkanal_typ': 'invandig',
            'rokror_diameter_mm': 150,
            'kontrollplan': 'eldstad - standard',
        },
    }
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            'indata.json'), 'w', encoding='utf-8') as fh:
        json.dump(rapport, fh, indent=2, ensure_ascii=False)
    print('OK indata.json skrivet')


if __name__ == '__main__':
    main()
