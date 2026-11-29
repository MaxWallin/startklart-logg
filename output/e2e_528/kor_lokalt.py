'''Session 528: genererar exempelplanritning for Taby LAHALL 12:9
med innervagg_finns=ja framfor och placement nara vastra yttervaggen
sa att det beraknade avstandet till innervaggen blir 0,80 m. Direkt
anrop till generate_planritning_inomhus_pdf; ingen server.'''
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


LAHALL_RECT = [(0.0, 0.0), (10.6, 0.0), (10.6, 13.7), (0.0, 13.7)]


def main():
    poly = Polygon(LAHALL_RECT)
    cx, cy = 1.35, 10.0
    rg = 0.0
    vgs = {'riktning_grad': rg,
           'innervagg_finns': 'ja',
           'sidor': ['framfor'],
           'brannbar': 'nej'}
    pdf_path = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.pdf')
    out, skala, paper = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(cx, cy),
        trakt='LAH\u00c4LL', block='12', enhet='9',
        output_path=pdf_path, rumsnamn='Vardagsrum',
        vaggsvar=vgs)
    print('skrev', out)
    print('skala=1:%d papper=%s' % (skala, paper))

    d = pymupdf.open(out)
    txt_all = []
    for i, p in enumerate(d):
        txt = p.get_text()
        txt_all.append(txt)
        print('--- sida %d (%s) ---' % (i + 1, p.rect))
        for line in txt.split('\n'):
            if line.strip():
                print(repr(line))
        pix = p.get_pixmap(dpi=150)
        png_path = os.path.join(HAR,
            'Planritning_exempel_innervagg_Lahall_12_9_sida%d.png' % (i + 1))
        pix.save(png_path)
        print('rend 150 dpi:', png_path)
    d.close()
    with open(os.path.join(HAR, 'planritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write('\n'.join(txt_all))

    h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    print('sha256(PDF):', h)


if __name__ == '__main__':
    main()
