# -*- coding: utf-8 -*-
'''Session 416 - fasadritningens titelruta och textblock ur route-zip.

Anvander /api/generate/eldstad (TestClient med mockad LM) sa att hela
produktionsvagen genomlops: route -> _bygg_fasad_dict -> rita_fasadritning.
Titelrutan ska innehalla 'Taby kommun' exakt en gang (routen anvander
KOMMUNNAMN['0160'] = 'Taby', inte 'Taby kommun'). Vagghojden i ritningen
ska matcha fasadsteget (2,7 m default). 150 dpi.'''
import io
import os
import sys
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(
    os.path.dirname(__file__), '..', '..')))

import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas as _c


os.environ.setdefault('LM_CLIENT_ID', 'dummy')
os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
os.environ.setdefault('STORAGE_BACKEND', 'local')

_HERE = os.path.dirname(os.path.abspath(__file__))


def _bygg_minimal_pdf():
    buf = io.BytesIO()
    c = _c.Canvas(buf, pagesize=A4)
    c.drawString(100, 700, 'test')
    c.save()
    return buf.getvalue()


_FAKE_PDF = _bygg_minimal_pdf()


def _bygg_poly():
    from shapely.geometry import Polygon
    return Polygon([(6600000.0, 1700000.0), (6600012.4, 1700000.0),
                     (6600012.4, 1700008.7), (6600000.0, 1700008.7)])


def _setup_lm(mock_lm):
    poly = _bygg_poly()
    mock_lm.download_fastighetsindelning.return_value = '/tmp/fi'
    mock_lm.find_fastighet_by_beteckning.return_value = {
        'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
        'kommunnamn': 'T\u00e4by',
        'bounds': (6599900.0, 1699900.0, 6600100.0, 1700100.0),
        'geometry': poly, 'area': 100.0, 'kommun_kod': '0160',
    }
    mock_lm.download_byggnader.return_value = '/tmp/bygg'
    mock_lm.find_byggnader_near.return_value = [{
        'geometry': poly, 'andamal': '', 'objekttyp': ''}]
    mock_lm.find_byggnader_within.return_value = [{
        'geometry': poly, 'andamal': '', 'objekttyp': ''}]
    mock_lm.find_granspunkter.return_value = []


def _kalla_route():
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from startklart.routes.eldstad import router, _etjanst_mapp_cache
    _etjanst_mapp_cache.clear()
    app = FastAPI()
    app.include_router(router)
    form = {
        'kommun_kod': '0160', 'trakt': 'LAHALL', 'block': '12',
        'enhet': '9', 'in_detaljplan': 'true',
        'tillverkare': 'Contura', 'modell': '510 Style',
        'effekt_kw': '6.0', 'rokgas_temp_c': '220',
        'verkningsgrad': '0.80', 'vikt_kg': '120.0',
        'rokror_diameter_mm': '150',
        'rokkanal_typ': 'befintlig',
        'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'tilluftsintag_grannhus': 'Nej',
        'placement_x': '6.2', 'placement_y': '4.35',
        'takform': 'sadeltak', 'vagghojd_m': '2,7',
        'taklutning_grader': '27',
    }
    files = [('dop_eldstad', ('dop.pdf', _FAKE_PDF, 'application/pdf'))]
    mod = 'startklart.routes.eldstad'
    with patch('%s.lm' % mod) as mock_lm, \
            patch('%s.fetch_ortofoto' % mod,
                  return_value=(None, None, None)), \
            patch('%s.fetch_vagar' % mod, return_value=[]), \
            patch('startklart.config.KUNDFLODE', True), \
            TestClient(app, raise_server_exceptions=False) as client:
        _setup_lm(mock_lm)
        resp = client.post('/api/generate/eldstad', data=form, files=files)
    _etjanst_mapp_cache.clear()
    assert resp.status_code == 200, resp.text
    body = resp.json()
    from startklart.deps import OUTPUT_DIR
    return os.path.join(OUTPUT_DIR, body['run_id'], 'fasadritning_1.pdf')


def _dump_titel(pdf_path, ut):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    rect = page.rect
    mat = pymupdf.Matrix(150 / 72, 150 / 72)
    clip = pymupdf.Rect(
        rect.x0 + rect.width * 0.55, rect.y0 + rect.height * 0.60,
        rect.x1, rect.y1)
    pix = page.get_pixmap(matrix=mat, clip=clip)
    pix.save(ut)
    doc.close()


def _dump_textblock(pdf_path, ut):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    rect = page.rect
    mat = pymupdf.Matrix(150 / 72, 150 / 72)
    clip = pymupdf.Rect(
        rect.x0, rect.y0 + rect.height * 0.55,
        rect.x0 + rect.width * 0.45, rect.y1)
    pix = page.get_pixmap(matrix=mat, clip=clip)
    pix.save(ut)
    doc.close()


def main():
    pdf_path = _kalla_route()
    titel = os.path.join(_HERE, 'fasad_titel.png')
    textbl = os.path.join(_HERE, 'fasad_textblock.png')
    _dump_titel(pdf_path, titel)
    _dump_textblock(pdf_path, textbl)
    doc = pymupdf.open(pdf_path)
    text = ''.join(page.get_text() for page in doc)
    doc.close()
    print('  skrev', titel)
    print('  skrev', textbl)
    print('  Taby-kommun-forekomster:', text.count('kommun'))
    print('  vagghojd i text:',
          'V\u00e4gg 2,70' in text or 'V\u00e4gg 2,7' in text)


if __name__ == '__main__':
    main()
