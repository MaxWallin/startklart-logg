'''Session 414: PDF-bilder for fasadritningens textblock, och
titelrutor pa fasadritning/planritning/situationsplan/kontrollplan.
Riktig trakt 'LAHALL' testas ocksa.'''
import io
import os

import pymupdf
from shapely.geometry import Polygon as _ShPoly

from startklart.generators.fasadritning import rita_fasadritning
from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
)
from startklart.generators.kontrollplan_eldstad import (
    generate_kontrollplan_eldstad,
)
from startklart.generators.situationsplan import generate_situationsplan
from startklart.routes.eldstad import _bygg_fasad_dict

_HERE = os.path.dirname(os.path.abspath(__file__))

_POLY = [(100000.0, 200000.0), (100012.4, 200000.0),
         (100012.4, 200008.7), (100000.0, 200008.7)]


def _rita_fasad_pdf(placement_xy):
    poly = _ShPoly(_POLY)
    d = _bygg_fasad_dict(
        poly, placement_xy[0], placement_xy[1], 'T\u00e4by kommun',
        'LAH\u00c4LL 12:9', 'befintlig', 'sadeltak',
        2.6, 27.0, None, 1.0, None)
    pdf, _, _ = rita_fasadritning(d)
    return pdf


def _dump_textblock(pdf_bytes, ut, hela=False):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    page = doc[0]
    rect = page.rect
    mat = pymupdf.Matrix(150 / 72, 150 / 72)
    if hela:
        pix = page.get_pixmap(matrix=mat)
        pix.save(ut)
    else:
        clip = pymupdf.Rect(
            rect.x0, rect.y0 + rect.height * 0.55,
            rect.x0 + rect.width * 0.45, rect.y1)
        pix = page.get_pixmap(matrix=mat, clip=clip)
        pix.save(ut)
    doc.close()


def _dump_titel(pdf_bytes, ut):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    page = doc[0]
    rect = page.rect
    mat = pymupdf.Matrix(150 / 72, 150 / 72)
    clip = pymupdf.Rect(
        rect.x0 + rect.width * 0.55, rect.y0 + rect.height * 0.60,
        rect.x1, rect.y1)
    pix = page.get_pixmap(matrix=mat, clip=clip)
    pix.save(ut)
    doc.close()


def main():
    pdf_fasad = _rita_fasad_pdf((6.2, 4.35))
    _dump_textblock(pdf_fasad, os.path.join(_HERE, 'fasad_textblock.png'))
    _dump_titel(pdf_fasad, os.path.join(_HERE, 'fasad_titel.png'))

    plan_pdf_path = os.path.join(_HERE, '_plan.pdf')
    poly = _ShPoly([(0, 0), (12.4, 0), (12.4, 8.7), (0, 8.7)])
    generate_planritning_inomhus_pdf(
        building_poly=poly,
        object_pos_m=(6.2, 4.35), skorsten_pos_m=(6.2, 4.35),
        object_type='eldstad', antal_vaningar=1,
        eldstad_vaning='bottenvaning',
        trakt='LAH\u00c4LL', block='12', enhet='9',
        output_path=plan_pdf_path, skala=100,
        beteckning='T\u00e4by Lah\u00e4ll 12:9')
    with open(plan_pdf_path, 'rb') as f:
        plan_data = f.read()
    doc = pymupdf.open(stream=plan_data, filetype='pdf')
    page = doc[0]
    rect = page.rect
    mat = pymupdf.Matrix(150 / 72, 150 / 72)
    clip = pymupdf.Rect(
        rect.x0, rect.y0, rect.x1, rect.y0 + rect.height * 0.25)
    pix = page.get_pixmap(matrix=mat, clip=clip)
    pix.save(os.path.join(_HERE, 'plan_titel.png'))
    doc.close()

    kp_pdf_path = os.path.join(_HERE, '_kontrollplan.pdf')
    generate_kontrollplan_eldstad(
        trakt='LAH\u00c4LL', block='12', enhet='9',
        beteckning='T\u00e4by Lah\u00e4ll 12:9',
        output_path=kp_pdf_path, rokkanal_typ='befintlig')
    with open(kp_pdf_path, 'rb') as f:
        data = f.read()
    doc = pymupdf.open(stream=data, filetype='pdf')
    page = doc[0]
    rect = page.rect
    mat = pymupdf.Matrix(150 / 72, 150 / 72)
    clip = pymupdf.Rect(
        rect.x0, rect.y0, rect.x1, rect.y0 + rect.height * 0.25)
    pix = page.get_pixmap(matrix=mat, clip=clip)
    pix.save(os.path.join(_HERE, 'kontrollplan_titel.png'))
    doc.close()

    situ_path = os.path.join(_HERE, 'situ.png')
    fast = {
        'geometry': _ShPoly([(0, 0), (100, 0), (100, 80), (0, 80)]),
        'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9'}
    generate_situationsplan(
        fast, [], None, mode='eldstad',
        beteckning='T\u00e4by Lah\u00e4ll 12:9',
        target_poly=_ShPoly([(40, 36), (60, 36), (60, 44), (40, 44)]),
        placement_m=(50, 40), output_path=situ_path)
    print('OK')


if __name__ == '__main__':
    main()
