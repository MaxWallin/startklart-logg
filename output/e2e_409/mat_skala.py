# -*- coding: utf-8 -*-
'''Mater skalor i genererade ritningar.

Kallas:
    python3 output/e2e_409/mat_skala.py

Ritar for Lahall 12:9 (langd 12.4, bredd 8.7, vagg 2.75, nock 4.92).
Mater:
  - fasadritning: axes-bredd, bredd pa langsida och gavel ur PDF (set_xlim pavarkan).
  - planritning_inomhus: axes-bredd, husbredd ur PDF.
  - situationsplan: axes-skala.
'''
import io
import os
import sys
import json

sys.path.insert(0, os.path.abspath('.'))

import fitz
from shapely.geometry import Polygon

from startklart.generators.fasadritning import rita_fasadritning


def _fasad_matning():
    d = dict(
        kommunnamn='Taby', beteckning='Taby Lahall 12:9',
        langd_m=12.4, bredd_m=8.7, takform='sadeltak',
        vagghojd_m=2.75, nockhojd_m=4.92,
        skorsten_over_nock_m=1.0, skorsten_x_m=6.2, skorsten_y_m=4.35,
    )
    pdf, _, meta = rita_fasadritning(d)
    doc = fitz.open(stream=pdf, filetype='pdf')
    page = doc[0]
    w_pts, h_pts = page.rect.width, page.rect.height
    w_mm = w_pts / 72.0 * 25.4
    h_mm = h_pts / 72.0 * 25.4
    svart_horisontal = []
    for d_ in page.get_drawings():
        for item in d_.get('items', []):
            if item[0] == 'l':
                p0, p1 = item[1], item[2]
                dy_pt = abs(p1.y - p0.y)
                dx_pt = abs(p1.x - p0.x)
                if dy_pt < 0.5 and dx_pt > 1.0:
                    y_pt = p0.y
                    x_mm_a = p0.x / 72.0 * 25.4
                    x_mm_b = p1.x / 72.0 * 25.4
                    svart_horisontal.append((min(x_mm_a, x_mm_b),
                                              max(x_mm_a, x_mm_b),
                                              y_pt))
    svart_horisontal.sort(key=lambda t: (t[2], t[0]))
    marklinjer = {}
    for xa, xb, y_pt in svart_horisontal:
        bredd = xb - xa
        if bredd > 50:
            key = round(y_pt)
            if key not in marklinjer or (xb - xa) > (marklinjer[key][1] - marklinjer[key][0]):
                marklinjer[key] = (xa, xb)
    rapport = {
        'sidformat': meta['sidformat'],
        'papper_w_mm': round(w_mm, 1),
        'papper_h_mm': round(h_mm, 1),
        'axes_langsida_mm': meta['langsida_mm'],
        'axes_gavel_mm': meta['gavel_mm'],
        'forvantad_langsida_mm_1_100': round(12.4 * 10, 1),
        'forvantad_gavel_mm_1_100': round(8.7 * 10, 1),
        'marklinjer_mm': {k: (round(v[0], 1), round(v[1], 1),
                                round(v[1] - v[0], 1))
                           for k, v in sorted(marklinjer.items())},
    }
    doc.close()
    return rapport


def _planritning_matning():
    try:
        from startklart.generators.planritning_inomhus import (
            generate_planritning_inomhus_pdf,
        )
    except ImportError:
        return {'fel': 'planritning_inomhus import failed'}
    poly = Polygon([(0, 0), (12.4, 0), (12.4, 8.7), (0, 8.7)])
    out_path = '/tmp/mat_plan.pdf'
    res = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(6.2, 4.35), skorsten_pos_m=(6.2, 4.35),
        object_type='eldstad', antal_vaningar=1,
        eldstad_vaning='bottenvaning', trakt='LAHALL', block='12', enhet='9',
        output_path=out_path, skala=100, beteckning='LAHALL 12:9',
    )
    if not isinstance(res, tuple) or res[0] is None:
        return {'fel': 'kunde ej skapa', 'res': repr(res)}
    doc = fitz.open(out_path)
    page = doc[0]
    w_mm = page.rect.width / 72.0 * 25.4
    h_mm = page.rect.height / 72.0 * 25.4
    svart_horisontal = []
    for d_ in page.get_drawings():
        for item in d_.get('items', []):
            if item[0] == 'l':
                p0, p1 = item[1], item[2]
                if abs(p1.y - p0.y) < 0.5:
                    dx_mm = abs(p1.x - p0.x) / 72.0 * 25.4
                    svart_horisontal.append(dx_mm)
    svart_horisontal.sort(reverse=True)
    doc.close()
    return {
        'papper_w_mm': round(w_mm, 1),
        'papper_h_mm': round(h_mm, 1),
        'skala_etikett': '1:100',
        'husbredd_m': 12.4,
        'forvantad_husbredd_mm_1_100': 124.0,
        'storsta_horisontella_linjer_mm': [round(v, 1) for v in svart_horisontal[:5]],
    }


def main():
    out = {
        'fasadritning': _fasad_matning(),
        'planritning_inomhus': _planritning_matning(),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
