# -*- coding: utf-8 -*-
'''Session 459 bilder: eldstadens och rivningens kontrollplan + bock-utsnitt.'''
import os
import sys
import tempfile

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
os.environ.setdefault('LM_CLIENT_ID', 'dummy')
os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
os.environ.setdefault('STORAGE_BACKEND', 'local')

from startklart.generators.kontrollplan_eldstad import (
    generate_kontrollplan_eldstad,
)
from startklart.generators.kontrollplan_rivning import (
    generate_kontrollplan_rivning,
)

_UT = os.path.dirname(os.path.abspath(__file__))


def _pdf_till_png(pdf_path, png_path, dpi=120, bbox=None):
    doc = pymupdf.open(pdf_path)
    p = doc[0]
    zoom = dpi / 72.0
    m = pymupdf.Matrix(zoom, zoom)
    if bbox is not None:
        clip = pymupdf.Rect(*bbox)
        pix = p.get_pixmap(matrix=m, clip=clip)
    else:
        pix = p.get_pixmap(matrix=m)
    pix.save(png_path)
    doc.close()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        kp_eld = os.path.join(tmp, 'eld.pdf')
        generate_kontrollplan_eldstad(
            trakt='LAHALL', block='12', enhet='9',
            beteckning='T\u00e4by Lah\u00e4ll 12:9',
            rokkanal_typ='befintlig', output_path=kp_eld)
        _pdf_till_png(kp_eld,
                      os.path.join(_UT, 'kontrollplan_eldstad_befintlig_sida1.png'))
        _pdf_till_png(kp_eld,
                      os.path.join(_UT, 'bock_utsnitt.png'),
                      dpi=400, bbox=(15, 250, 50, 310))
        kp_riv = os.path.join(tmp, 'riv.pdf')
        generate_kontrollplan_rivning(
            {'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
             'kommunnamn': 'T\u00e4by'},
            {'typ': 'Garage'}, output_path=kp_riv, kommun_namn='T\u00e4by')
        _pdf_till_png(kp_riv,
                      os.path.join(_UT, 'kontrollplan_rivning_sida1.png'))
    print('OK')


if __name__ == '__main__':
    main()
