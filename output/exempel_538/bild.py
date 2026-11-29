'''Session 538: exempel med namnruta, norrpil och skalstock. Tva PDF:er
for Lahall 12:9 i Taby: den ena med innervagg, den andra utan.
Sakna Stockholm-defaulten - kommun ges exakt som i flodet (Taby).'''
import hashlib
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

import pymupdf
from shapely.geometry import Polygon

from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
)


_POLY = Polygon([(0, 0), (10.6, 0), (10.6, 13.7), (0, 13.7)])


def _skriv(pdfp, pngp, vgs, pos):
    out, skala, paper = generate_planritning_inomhus_pdf(
        _POLY, object_pos_m=pos,
        trakt='LAH\u00c4LL', block='12', enhet='9',
        output_path=pdfp, rumsnamn='Vardagsrum', vaggsvar=vgs,
        kommunnamn='T\u00e4by')
    print('skrev', out, 'skala=1:%d papper=%s' % (skala, paper))
    d = pymupdf.open(out)
    for i, page in enumerate(d):
        txt = page.get_text()
        print('--- sida %d ---' % (i + 1))
        for line in txt.split('\n'):
            if line.strip():
                print(repr(line))
        pix = page.get_pixmap(dpi=200)
        pix.save(pngp)
    d.close()
    h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    print('sha256(PDF):', h)
    hp = hashlib.sha256(open(pngp, 'rb').read()).hexdigest()
    print('sha256(PNG):', hp)
    print('skrev', pngp)


def main():
    vgs_innervagg = {'riktning_grad': 180.0,
                     'innervagg_finns': 'ja',
                     'sidor': ['hoger'], 'brannbar': 'nej',
                     'innervagg_avstand_m': {'hoger': 0.60}}
    pdfp1 = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.pdf')
    pngp1 = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.png')
    _skriv(pdfp1, pngp1, vgs_innervagg, (1.25, 6.85))

    vgs_utan = {'innervagg_finns': 'nej', 'sidor': [], 'brannbar': ''}
    pdfp2 = os.path.join(HAR, 'Planritning_exempel_Lahall_12_9.pdf')
    pngp2 = os.path.join(HAR, 'Planritning_exempel_Lahall_12_9.png')
    _skriv(pdfp2, pngp2, vgs_utan, (1.4, 10.0))


if __name__ == '__main__':
    main()
