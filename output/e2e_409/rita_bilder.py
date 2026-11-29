# -*- coding: utf-8 -*-
'''Genererar fasadritning-bilder for session 409.

- fasadritning_fore.png: visar hoptryckningen fore rattningen.
- fasadritning_nara_nock.png, fasadritning_mitt.png, fasadritning_nara_takfot.png.
'''
import io
import os
import sys

sys.path.insert(0, os.path.abspath('.'))

import pymupdf

from startklart.generators.fasadritning import rita_fasadritning


def _rita(d, ut_png_150, ut_pdf=None):
    pdf, _, meta = rita_fasadritning(d)
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    page = doc[0]
    pix = page.get_pixmap(dpi=150)
    pix.save(ut_png_150)
    if ut_pdf:
        with open(ut_pdf, 'wb') as fp:
            fp.write(pdf)
    doc.close()
    return meta


def _d(sk_y, poly=None, skorsten_punkt=None):
    d = dict(kommunnamn='T\u00e4by', beteckning='T\u00e4by LAH\u00c4LL 12:9',
             langd_m=12.4, bredd_m=8.7, takform='sadeltak',
             vagghojd_m=2.75, nockhojd_m=4.92,
             skorsten_over_nock_m=1.0,
             skorsten_x_m=6.2, skorsten_y_m=sk_y)
    if poly is not None:
        d['polygon'] = poly
    if skorsten_punkt is not None:
        d['skorsten_punkt'] = skorsten_punkt
    return d


def main():
    out = os.path.abspath('output/e2e_409')
    os.makedirs(out, exist_ok=True)
    poly = [(0, 0), (12.4, 0), (12.4, 8.7), (0, 8.7)]
    for namn, sk_y in (('nara_nock', 4.35), ('mitt', 4.35),
                        ('nara_takfot', 0.6)):
        d = _d(sk_y, poly=poly, skorsten_punkt=(6.2, sk_y))
        m = _rita(d, os.path.join(out, 'fasadritning_' + namn + '.png'),
                   os.path.join(out, 'fasadritning_' + namn + '.pdf'))
        print(namn, m['sidformat'], m['langsida_mm'], m['gavel_mm'])


if __name__ == '__main__':
    main()
