'''Session 370: PDF-planritningar fyra fall for 0160 LAH\u00c4LL 12:9.
Full UI-flode mot localhost:8000.'''
import io
import os
import sys
import time
import zipfile

import pymupdf
from playwright.sync_api import sync_playwright

ROT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROT, 'scripts'))
sys.path.insert(0, os.path.join(ROT, 'output', 'e2e_369'))

from skarmar import (_till_steg3_lahall as _till_steg3,
                      _hamta_planritning as _hamta)

BASE = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def _satt_pos(page, cx, cy, rg, sidor, finns='nej'):
    return page.evaluate(
        '(a) => {\n'
        '  _KUNDFLODE = true;\n'
        '  eldRiktningGrad = a.rg; eldRiktningManual = true;\n'
        '  var snap = _eldSnapRektTillInre(a.cx, a.cy, a.rg);\n'
        '  eldPlacement = { x: snap[0], y: snap[1] };\n'
        '  eldZonerSvar = { innervagg_finns: a.finns, sidor: a.sidor,\n'
        '    brannbar: a.sidor.length > 0 ? "ja" : "" };\n'
        '  eldDrawCanvas(); eldZonerRender();\n'
        '  return {x: eldPlacement.x, y: eldPlacement.y};\n'
        '}', {'cx': cx, 'cy': cy, 'rg': rg, 'sidor': sidor,
               'finns': finns})


def main():
    os.makedirs(UT, exist_ok=True)
    fall = [
        ('plan_mitt.png', 5.3, 6.85, 0.0, [], 'nej'),
        ('plan_horn.png', 0.9, 11.5, 150.0, [], 'nej'),
        ('plan_notch.png', 1.3, 10.0, 191.5, [], 'nej'),
        ('plan_mitt_fv.png', 5.3, 6.85, 0.0, ['framfor', 'vanster'], 'ja'),
        ('plan_horn_v.png', 0.9, 11.5, 150.0, ['vanster'], 'ja'),
    ]
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        for fil, cx, cy, rg, sidor, finns in fall:
            ctx = br.new_context(viewport={'width': 1440, 'height': 900})
            page = ctx.new_page()
            try:
                _till_steg3(page)
                info = _satt_pos(page, cx, cy, rg, sidor, finns)
                print('%s: %s' % (fil, info))
                _hamta(page, os.path.join(UT, fil))
            finally:
                ctx.close()
        br.close()


if __name__ == '__main__':
    main()
