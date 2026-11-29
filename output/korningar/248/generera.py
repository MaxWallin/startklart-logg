# -*- coding: utf-8 -*-
'''Session 248: generera guide-PDF + PNG av sida 1 for granskning.

0162 MENJA 6 lov utan fasadfoton -> paminnelse Danderyd.
0188 MARUM 8:32 anmalan med ett fasadfoto -> ingen paminnelse.
'''
import os
import sys
import tempfile

os.environ.setdefault('LM_CLIENT_ID', 'dummy')
os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
os.environ.setdefault('STORAGE_BACKEND', 'local')

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__),
                                     '..', '..', '..'))
sys.path.insert(0, ROOT)

import pypdfium2 as pdfium

from startklart.config import KOMMUNNAMN
from startklart.generators.kundguide_rivning import generate_kundguide_rivning
from startklart.zip_handlingar import rivning_entries


UT = os.path.dirname(__file__)


def _skriv(path, data=b'%PDF-1.4 x'):
    with open(path, 'wb') as f:
        f.write(data)


def _proj(tmp, legal_type, fasadfoto):
    _skriv(os.path.join(tmp, 'rivningsplan.pdf'))
    _skriv(os.path.join(tmp, 'kontrollplan_rivning.pdf'))
    _skriv(os.path.join(tmp, 'materialinventering.pdf'))
    if legal_type == 'lov':
        _skriv(os.path.join(tmp, 'situationsplan.png'), b'PNGDATA')
    if fasadfoto:
        _skriv(os.path.join(tmp, 'fasad_foto_1.jpg'), b'JPGDATA')


def _rendera(kod, legal_type, beteckning, filnamn, fasadfoto):
    with tempfile.TemporaryDirectory() as tmp:
        _proj(tmp, legal_type, fasadfoto)
        entries = [arc for _s, arc in rivning_entries(tmp)]
        pdf_path = os.path.join(UT, filnamn + '.pdf')
        generate_kundguide_rivning(
            kommun_kod=kod,
            kommunnamn=KOMMUNNAMN[kod],
            legal_type=legal_type,
            beteckning=beteckning,
            output_path=pdf_path,
            zip_filnamn=entries,
        )
    pdf = pdfium.PdfDocument(pdf_path)
    sida1 = pdf[0].render(scale=2.0).to_pil()
    png_path = os.path.join(UT, filnamn + '_sida1.png')
    sida1.save(png_path)
    print(pdf_path)
    print(png_path)


_rendera('0162', 'lov', 'MENJA 6',
         'Guide_rivning_0162_MENJA_6_lov_utan_foton', fasadfoto=False)
_rendera('0188', 'anmalan', 'MARUM 8:32',
         'Guide_rivning_0188_MARUM_8_32_anmalan_med_foto', fasadfoto=True)
