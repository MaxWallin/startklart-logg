# -*- coding: utf-8 -*-
'''Generera om 244:s tva guider + 0160 lov; rendera sida 1 som PNG.'''
import os
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')))

os.environ.setdefault('LM_CLIENT_ID', 'dummy')
os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
os.environ.setdefault('STORAGE_BACKEND', 'local')

import pypdfium2 as pdfium

from startklart.config import KOMMUNNAMN
from startklart.generators.kundguide_rivning import generate_kundguide_rivning
from startklart.zip_handlingar import rivning_entries


_UT = os.path.dirname(os.path.abspath(__file__))


def _skriv(path, data=b'%PDF-1.4 x'):
    with open(path, 'wb') as f:
        f.write(data)


def _bygg(proj, legal_type, med_foto=False):
    _skriv(os.path.join(proj, 'rivningsplan.pdf'))
    _skriv(os.path.join(proj, 'kontrollplan_rivning.pdf'))
    _skriv(os.path.join(proj, 'materialinventering.pdf'))
    if legal_type == 'lov':
        _skriv(os.path.join(proj, 'situationsplan.png'), b'PNGDATA')
    if med_foto:
        _skriv(os.path.join(proj, 'fasad_foto_1.jpg'), b'JPGDATA')


def _render_png(pdf_path, png_path):
    pdf = pdfium.PdfDocument(pdf_path)
    pg = pdf[0]
    bmp = pg.render(scale=2.0)
    bmp.to_pil().save(png_path)


def _generera(kod, legal_type, beteckning, suffix, med_foto=False):
    with tempfile.TemporaryDirectory() as tmp:
        _bygg(tmp, legal_type, med_foto=med_foto)
        entries = [arc for _s, arc in rivning_entries(tmp)]
        pdf_path = os.path.join(_UT, 'Guide_rivning_' + suffix + '.pdf')
        generate_kundguide_rivning(
            kommun_kod=kod,
            kommunnamn=KOMMUNNAMN[kod],
            legal_type=legal_type,
            beteckning=beteckning,
            output_path=pdf_path,
            zip_filnamn=entries,
        )
        png_path = pdf_path[:-4] + '_sida1.png'
        _render_png(pdf_path, png_path)
        print(pdf_path)
        print(png_path)


if __name__ == '__main__':
    _generera('0117', 'anmalan', 'MARGRETELUND 13:4', '0117_MARGRETELUND_13_4_anmalan')
    _generera('0162', 'lov', 'MENJA 6', '0162_MENJA_6_lov', med_foto=True)
    _generera('0160', 'lov', 'HACKSTA 1:14', '0160_HACKSTA_1_14_lov', med_foto=True)
