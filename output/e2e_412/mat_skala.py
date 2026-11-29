# -*- coding: utf-8 -*-
'''Mater skalor i ovriga ritningar (planritning_inomhus, situationsplan,
takplansritning, planskiss inom fasadritning). Rivningsplan har ingen
geometrisk skala (textdokument via ReportLab) — rapporteras som N/A.

Kallas:
    python3 output/e2e_412/mat_skala.py
'''
import io
import json
import os
import sys

sys.path.insert(0, os.path.abspath('.'))

import fitz
from shapely.geometry import Polygon

from startklart.generators.fasadritning import rita_fasadritning
from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
)
from startklart.generators.situationsplan import (
    generate_situationsplan_pdf,
)


LANGD_M = 12.4
BREDD_M = 8.7
VAGG_M = 2.75
NOCK_M = 4.92


def _mm(p):
    return p / 72.0 * 25.4


def _linjer_fran_sida(page):
    hor = []
    ver = []
    for d_ in page.get_drawings():
        for item in d_.get('items', []):
            if item[0] != 'l':
                continue
            p0, p1 = item[1], item[2]
            dx = _mm(abs(p1.x - p0.x))
            dy = _mm(abs(p1.y - p0.y))
            if dy < 0.1 and dx > 0.5:
                hor.append(dx)
            if dx < 0.1 and dy > 0.5:
                ver.append(dy)
    hor.sort(reverse=True)
    ver.sort(reverse=True)
    return hor, ver


def _ritningar_bbox_mm(page, min_w_mm=20.0):
    '''Returnerar list over draw-rects (polyliner, polygoner) i mm.'''
    out = []
    for d_ in page.get_drawings():
        rect = d_.get('rect')
        if rect is None:
            continue
        w = _mm(rect.x1 - rect.x0)
        h = _mm(rect.y1 - rect.y0)
        if w >= min_w_mm or h >= min_w_mm:
            out.append((round(w, 2), round(h, 2),
                        (round(_mm(rect.x0), 1), round(_mm(rect.y0), 1))))
    out.sort(reverse=True)
    return out


def _hitta_skala_text(page):
    txt = page.get_text() or ''
    import re
    m = re.findall(r'[Ss]kala\s*1[:\s]*([0-9]{2,5})', txt)
    if m:
        return sorted(set(int(x) for x in m))
    return []


def _planskiss_mm(page, pap_w_mm, pap_h_mm):
    txt_mm = []
    for d_ in page.get_drawings():
        for item in d_.get('items', []):
            if item[0] != 'l':
                continue
            p0, p1 = item[1], item[2]
            x_mm_0 = _mm(p0.x)
            y_mm_0 = pap_h_mm - _mm(p0.y)
            x_mm_1 = _mm(p1.x)
            y_mm_1 = pap_h_mm - _mm(p1.y)
            txt_mm.append((x_mm_0, y_mm_0, x_mm_1, y_mm_1))
    return txt_mm


def mat_planritning():
    poly = Polygon([(0, 0), (LANGD_M, 0), (LANGD_M, BREDD_M), (0, BREDD_M)])
    out = '/tmp/mat412_plan.pdf'
    res = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(6.2, 4.35), skorsten_pos_m=(6.2, 4.35),
        object_type='eldstad', antal_vaningar=1,
        eldstad_vaning='bottenvaning', trakt='LAHALL', block='12', enhet='9',
        output_path=out, skala=100, beteckning='LAHALL 12:9',
    )
    if not isinstance(res, tuple) or res[0] is None:
        return {'fel': repr(res)}
    doc = fitz.open(out)
    page = doc[0]
    pap_w_mm = _mm(page.rect.width)
    pap_h_mm = _mm(page.rect.height)
    hor, ver = _linjer_fran_sida(page)
    rects = _ritningar_bbox_mm(page, min_w_mm=20.0)
    skalor = _hitta_skala_text(page)
    doc.close()
    forv_lang = LANGD_M * 1000.0 / 100.0
    forv_bredd = BREDD_M * 1000.0 / 100.0
    hus = None
    for w, h, pos in rects:
        if abs(w - forv_lang) / forv_lang <= 0.02 and abs(h - forv_bredd) / forv_bredd <= 0.02:
            hus = (w, h, pos)
            break
    fel = abs(hus[0] - forv_lang) / forv_lang if hus else 1.0
    return {
        'papper_mm': (round(pap_w_mm, 1), round(pap_h_mm, 1)),
        'angiven_skala_text': skalor,
        'verklig_langd_m': LANGD_M,
        'verklig_bredd_m': BREDD_M,
        'forvantad_langd_mm_1_100': forv_lang,
        'forvantad_bredd_mm_1_100': forv_bredd,
        'storsta_hor_mm': [round(v, 1) for v in hor[:3]],
        'storsta_ver_mm': [round(v, 1) for v in ver[:3]],
        'storsta_bbox_rects_mm': rects[:5],
        'hus_bbox_mm': hus,
        'fel_bbox_procent': round(fel * 100.0, 2),
        'ratt_1_procent': fel <= 0.01,
    }


def mat_situationsplan():
    cx, cy = 100000.0, 6600000.0
    half = 20.0
    fast_poly = Polygon([
        (cx - half, cy - half),
        (cx + half, cy - half),
        (cx + half, cy + half),
        (cx - half, cy + half),
    ])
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
    out = '/tmp/mat412_situ.pdf'
    res = generate_situationsplan_pdf(
        fastighet, byggnader, ny_byggnad_sweref=None,
        output_path=out, mode='eldstad', placement_m=(0.5, 0.5),
        beteckning='LAHALL 12:9',
    )
    if not isinstance(res, tuple) or res[0] is None:
        return {'fel': repr(res)}
    skala = res[1]
    papper = res[2]
    doc = fitz.open(out)
    page = doc[0]
    pap_w_mm = _mm(page.rect.width)
    pap_h_mm = _mm(page.rect.height)
    hor, ver = _linjer_fran_sida(page)
    rects = _ritningar_bbox_mm(page, min_w_mm=5.0)
    skalor = _hitta_skala_text(page)
    doc.close()
    forv_lang = LANGD_M * 1000.0 / skala
    forv_bredd = BREDD_M * 1000.0 / skala
    bygg = None
    tol = 0.02
    for w, h, pos in rects:
        if (abs(w - forv_lang) / forv_lang <= tol and
                abs(h - forv_bredd) / forv_bredd <= tol):
            bygg = (w, h, pos)
            break
    fel = abs(bygg[0] - forv_lang) / forv_lang if bygg else None
    return {
        'papper_mm': (round(pap_w_mm, 1), round(pap_h_mm, 1)),
        'papperstorlek_api': papper,
        'skala_api': skala,
        'skala_text': skalor,
        'forvantad_langd_mm': forv_lang,
        'forvantad_bredd_mm': forv_bredd,
        'storsta_bbox_rects_mm': rects[:5],
        'bygg_bbox_mm': bygg,
        'fel_procent': round(fel * 100.0, 2) if fel is not None else None,
        'ratt_1_procent': (fel is not None and fel <= 0.01),
    }


def mat_planskiss():
    polygon = [
        (0.0, 0.0),
        (LANGD_M, 0.0),
        (LANGD_M, BREDD_M),
        (0.0, BREDD_M),
    ]
    d = dict(
        kommunnamn='Taby', beteckning='Taby Lahall 12:9',
        langd_m=LANGD_M, bredd_m=BREDD_M, takform='sadeltak',
        vagghojd_m=VAGG_M, nockhojd_m=NOCK_M,
        skorsten_x_m=6.2, skorsten_y_m=4.35,
        polygon=polygon, skorsten_punkt=(6.2, 4.35),
    )
    pdf, _, meta = rita_fasadritning(d)
    doc = fitz.open(stream=pdf, filetype='pdf')
    page = doc[0]
    pap_w_mm = _mm(page.rect.width)
    pap_h_mm = _mm(page.rect.height)
    bbox = meta.get('planskiss_bbox_mm')
    forv_lang = LANGD_M * 1000.0 / 200.0
    forv_bredd = BREDD_M * 1000.0 / 200.0
    kand = None
    if bbox is not None:
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        kand = (round(max(w, h), 2), round(min(w, h), 2))
    doc.close()
    fel = None
    if kand is not None:
        fel = abs(kand[0] - forv_lang) / forv_lang
    return {
        'papper_mm': (round(pap_w_mm, 1), round(pap_h_mm, 1)),
        'angiven_skala': '1:200',
        'forvantad_langd_mm': forv_lang,
        'forvantad_bredd_mm': forv_bredd,
        'planskiss_bbox_mm': bbox,
        'planskiss_langsida_mm': meta.get('planskiss_langsida_mm'),
        'kandidat_mm': kand,
        'fel_procent': round(fel * 100.0, 2) if fel is not None else None,
        'ratt_1_procent': (fel is not None and fel <= 0.01),
    }


def mat_takplansritning():
    return {
        'kommentar': 'generate_takplansritning anvander bbox_inches=tight och '
                     'ingen pap-mm layout. Angiven skala text "1:100" men den '
                     'bygger inte axes efter mm — matning ej meningsfull som '
                     'absolut skala. Kontrolleras i test via metadata.',
        'angiven_skala_text': '1:100',
        'ratt_1_procent': None,
    }


def mat_rivningsplan():
    return {
        'kommentar': 'generate_rivningsplan ar ReportLab-text (ingen ritning).',
        'angiven_skala': 'N/A',
        'ratt_1_procent': None,
    }


def main():
    out = {
        'planritning_inomhus': mat_planritning(),
        'situationsplan': mat_situationsplan(),
        'planskiss_i_fasadritning': mat_planskiss(),
        'takplansritning': mat_takplansritning(),
        'rivningsplan': mat_rivningsplan(),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
