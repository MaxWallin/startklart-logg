# -*- coding: utf-8 -*-
'''Genererar bilder EFTER rattning: planritning_inomhus, situationsplan,
planskiss (via fasadritning). PDF:er konverteras till PNG for granskning.'''
import os
import sys

sys.path.insert(0, os.path.abspath('.'))

import pymupdf
from shapely.geometry import Polygon

from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
)
from startklart.generators.situationsplan import (
    generate_situationsplan_pdf,
)
from startklart.generators.fasadritning import rita_fasadritning


OUT = 'output/e2e_412'
LANGD_M, BREDD_M = 12.4, 8.7


def _pdf_to_png(pdf_path, png_path, dpi=150):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    mat = pymupdf.Matrix(dpi / 72.0, dpi / 72.0)
    pix = page.get_pixmap(matrix=mat)
    pix.save(png_path)
    doc.close()


def planritning():
    poly = Polygon([(0, 0), (LANGD_M, 0), (LANGD_M, BREDD_M), (0, BREDD_M)])
    out_pdf = os.path.join(OUT, 'planritning_efter.pdf')
    out_png = os.path.join(OUT, 'planritning_efter.png')
    generate_planritning_inomhus_pdf(
        poly, object_pos_m=(6.2, 4.35), skorsten_pos_m=(6.2, 4.35),
        object_type='eldstad', antal_vaningar=1,
        eldstad_vaning='bottenvaning', trakt='LAHALL', block='12', enhet='9',
        output_path=out_pdf, skala=100, beteckning='LAHALL 12:9',
    )
    _pdf_to_png(out_pdf, out_png)
    print('skrev', out_pdf, 'och', out_png)


def situationsplan():
    cx, cy = 100000.0, 6600000.0
    fast_poly = Polygon([(cx - 20, cy - 20), (cx + 20, cy - 20),
                        (cx + 20, cy + 20), (cx - 20, cy + 20)])
    bygg_poly = Polygon([
        (cx - LANGD_M / 2.0, cy - BREDD_M / 2.0),
        (cx + LANGD_M / 2.0, cy - BREDD_M / 2.0),
        (cx + LANGD_M / 2.0, cy + BREDD_M / 2.0),
        (cx - LANGD_M / 2.0, cy + BREDD_M / 2.0),
    ])
    fastighet = {
        'geometry': fast_poly, 'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
    }
    byggnader = [{'geometry': bygg_poly}]
    out_pdf = os.path.join(OUT, 'situationsplan_efter.pdf')
    out_png = os.path.join(OUT, 'situationsplan_efter.png')
    generate_situationsplan_pdf(
        fastighet, byggnader, ny_byggnad_sweref=None,
        output_path=out_pdf, mode='eldstad', placement_m=(0.5, 0.5),
        beteckning='LAHALL 12:9',
    )
    _pdf_to_png(out_pdf, out_png)
    print('skrev', out_pdf, 'och', out_png)


def fasadritning_med_planskiss():
    polygon = [(0.0, 0.0), (LANGD_M, 0.0), (LANGD_M, BREDD_M), (0.0, BREDD_M)]
    d = dict(
        kommunnamn='Taby', beteckning='Taby LAHALL 12:9',
        langd_m=LANGD_M, bredd_m=BREDD_M, takform='sadeltak',
        vagghojd_m=2.75, nockhojd_m=4.92,
        skorsten_x_m=6.2, skorsten_y_m=4.35,
        polygon=polygon, skorsten_punkt=(6.2, 4.35),
    )
    pdf_bytes, png_bytes, _ = rita_fasadritning(d)
    out_pdf = os.path.join(OUT, 'fasadritning_med_planskiss_efter.pdf')
    out_png = os.path.join(OUT, 'fasadritning_med_planskiss_efter.png')
    with open(out_pdf, 'wb') as f:
        f.write(pdf_bytes)
    with open(out_png, 'wb') as f:
        f.write(png_bytes)
    print('skrev', out_pdf, 'och', out_png)


def main():
    os.makedirs(OUT, exist_ok=True)
    planritning()
    situationsplan()
    fasadritning_med_planskiss()


if __name__ == '__main__':
    main()
