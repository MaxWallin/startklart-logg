'''Session 532: exempelbilaga till kommunmejlet - planritning
Lahall 12:9 med innervagg norr om eldstaden 0,60 m, sida='hoger'.

Layout: eldstad vid vastra ytterv., rg=180 (framsidan ost),
innervagg pa 'hoger'-sidan (= norr sett framifran vid rg=180) med
avstand 0,60 m. Kallar samma generator som exempel_530/bild.py.
'''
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


def _skriv_lahall(pdfp, pngp):
    poly = Polygon([(0, 0), (10.6, 0), (10.6, 13.7), (0, 13.7)])
    vgs = {'riktning_grad': 180.0,
           'innervagg_finns': 'ja',
           'sidor': ['hoger'], 'brannbar': 'nej',
           'innervagg_avstand_m': {'hoger': 0.60}}
    out, skala, paper = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(1.25, 6.85),
        trakt='LAH\u00c4LL', block='12', enhet='9',
        output_path=pdfp, rumsnamn='Vardagsrum', vaggsvar=vgs)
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
    pdfp = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.pdf')
    pngp = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.png')
    _skriv_lahall(pdfp, pngp)


if __name__ == '__main__':
    main()
