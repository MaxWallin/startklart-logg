# -*- coding: utf-8 -*-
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

_UT = os.path.dirname(os.path.abspath(__file__))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        kp = os.path.join(tmp, 'eld.pdf')
        generate_kontrollplan_eldstad(
            trakt='LAHALL', block='12', enhet='9',
            beteckning='T\u00e4by Lah\u00e4ll 12:9',
            rokkanal_typ='befintlig', output_path=kp)
        doc = pymupdf.open(kp)
        p = doc[0]
        txt = p.get_text()
        for rad in txt.split('\n'):
            if 'K\u00e4lla' in rad:
                print('KALLRAD:', repr(rad))
        m = pymupdf.Matrix(300 / 72.0, 300 / 72.0)
        clip = pymupdf.Rect(10, 740, 600, 800)
        pix = p.get_pixmap(matrix=m, clip=clip)
        pix.save(os.path.join(_UT, 'kallrad_zoom.png'))
        doc.close()
    print('OK')


if __name__ == '__main__':
    main()
