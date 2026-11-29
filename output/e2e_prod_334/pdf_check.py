#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Las PDF-text ur 2_Planritning.pdf, 3_Fasadritning.pdf (0160) och
1_Planritning.pdf, 2_Fasadritning.pdf (0117). Rendera planritning och
fasadritning for 0117 till PNG.'''
import os
import re
import sys
import zipfile

import fitz

HAR = os.path.dirname(os.path.abspath(__file__))


def _las(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    text = []
    for p in doc:
        text.append(p.get_text())
    return '\n'.join(text)


def _rendera_till_png(pdf_bytes, utfil, dpi=200):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    pix = doc[0].get_pixmap(dpi=dpi)
    pix.save(utfil)
    print('skrev', utfil, pix.width, 'x', pix.height)


def _kontroll(kommun, zip_namn, plan_namn, fasad_namn):
    zp = os.path.join(HAR, 'paket_%s.zip' % kommun)
    with zipfile.ZipFile(zp) as z:
        plan_b = z.read(plan_namn)
        fasad_b = z.read(fasad_namn)
    plan_t = _las(plan_b)
    fasad_t = _las(fasad_b)
    print('==', kommun, '==')
    print('fasad "Skorsten over takbelaggning":',
          'Skorsten \u00f6ver takbel\u00e4ggning' in fasad_t)
    print('fasad "Skorsten over nock":',
          'Skorsten \u00f6ver nock' in fasad_t)
    print('plan VARDAGSRUM:', 'VARDAGSRUM' in plan_t)
    print('plan "Avstand till vagg":',
          'Avst\u00e5nd till v\u00e4gg' in plan_t)
    print('plan "yttervagg":', 'ytterv\u00e4gg' in plan_t)
    print('plan "innervagg":', 'innerv\u00e4gg' in plan_t)
    # Grab lines that mention wall-distances
    for line in plan_t.split('\n'):
        if ('ytterv' in line or 'innerv' in line
                or 'Avst' in line or 'cm' in line):
            print('   plan-rad:', line.strip())
    with open(os.path.join(HAR, 'planritning_%s_text.txt' % kommun),
              'w', encoding='utf-8') as f:
        f.write(plan_t)
    with open(os.path.join(HAR, 'fasadritning_%s_text.txt' % kommun),
              'w', encoding='utf-8') as f:
        f.write(fasad_t)
    # Rendera 0117 planritning + fasad till PNG for Read
    if kommun == '0117':
        _rendera_till_png(plan_b, os.path.join(HAR, '0117_planritning.png'))
        _rendera_till_png(fasad_b, os.path.join(HAR, '0117_fasad.png'))
        with open(os.path.join(HAR, 'planritning_0117.pdf'), 'wb') as f:
            f.write(plan_b)
        with open(os.path.join(HAR, 'fasadritning_0117.pdf'), 'wb') as f:
            f.write(fasad_b)


def main():
    _kontroll('0160', 'paket_0160.zip',
              '2_Planritning.pdf', '3_Fasadritning.pdf')
    _kontroll('0117', 'paket_0117.zip',
              '1_Planritning.pdf', '2_Fasadritning.pdf')


if __name__ == '__main__':
    main()
