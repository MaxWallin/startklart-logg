'''Session 531: samma Lahall 12:9 som 530, men efter rattning sa att
mattetiketterna hamnar vid sin egen pil.

Layout: eldstad vid vastra ytterv., rg=180, innervagg pa "vanster"-sidan
(= norr vid rg=180) med avstand 0,60 m. Yttervagg vaster 0,70 m.
Kallar samma generator som e2e_528b/bilder.py.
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
           'sidor': ['vanster'], 'brannbar': 'nej',
           'innervagg_avstand_m': {'vanster': 0.60}}
    info = {}
    out, skala, paper = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(1.25, 6.85),
        trakt='LAH\u00c4LL', block='12', enhet='9',
        output_path=pdfp, rumsnamn='Vardagsrum', vaggsvar=vgs,
        _pil_info_out=info)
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
    print('--- pil_info ---')
    for p in info['pilar']:
        print('typ=%s label=%s start=%s fot=%s etikett=%s bbox=%s' % (
            p['typ'], p['label'], p['start'], p['fot'],
            p['etikett_center'], p['label_bbox']))


def main():
    pdfp = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.pdf')
    pngp = os.path.join(HAR,
        'Planritning_exempel_innervagg_Lahall_12_9.png')
    _skriv_lahall(pdfp, pngp)


if __name__ == '__main__':
    main()
