'''Session 368: skarmbilder for steg 3 pa dator (1440, 1280) och iPhone (390).

iPhone: eldstaden placerad, A-omrade, pilar, Ja + Framfor/Vanster.
Dator: eldstaden placerad som i 365 (pres_steg3_placering).'''
import os
import sys
import time

from playwright.sync_api import sync_playwright

ROT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

import e2e_316 as _b
from matning import till_steg3_lahall

BASE = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def placera_mitten(page, rg=180.0):
    return page.evaluate(
        '(a) => {\n'
        '  _KUNDFLODE = true;\n'
        '  var tx = eldBW / 2, ty = eldBH / 2;\n'
        '  eldRiktningGrad = a.rg; eldRiktningManual = true;\n'
        '  var snap = _eldSnapRektTillInre(tx, ty, a.rg);\n'
        '  eldPlacement = { x: snap[0], y: snap[1] };\n'
        '  eldZonerSvar = {};\n'
        '  eldDrawCanvas(); eldZonerRender();\n'
        '  return {x: eldPlacement.x, y: eldPlacement.y};\n'
        '}', {'rg': rg})


def valj_ja_framfor_vanster(page):
    page.evaluate('''() => {
        _eldSetInnervFinns('ja');
        _eldToggleInnervSida('framfor');
        _eldToggleInnervSida('vanster');
    }''')
    time.sleep(0.4)


def _en_iphone(br):
    ctx = br.new_context(viewport={'width': 390, 'height': 844})
    page = ctx.new_page()
    try:
        till_steg3_lahall(page)
        placera_mitten(page, 180.0)
        time.sleep(0.4)
        valj_ja_framfor_vanster(page)
        _b._los_header(page)
        page.screenshot(
            path=os.path.join(UT, 'steg3_iphone.png'),
            full_page=True)
        print('OK steg3_iphone.png')
    finally:
        ctx.close()


def main():
    os.makedirs(UT, exist_ok=True)
    bara_iphone = ('--bara-iphone' in sys.argv)
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        if not bara_iphone:
            ctx = br.new_context(viewport={'width': 1440, 'height': 900},
                                 device_scale_factor=2.0)
            page = ctx.new_page()
            try:
                till_steg3_lahall(page)
                placera_mitten(page, 180.0)
                time.sleep(0.4)
                _b._los_header(page)
                page.screenshot(
                    path=os.path.join(UT, 'steg3_dator_1440.png'),
                    full_page=True)
                print('OK steg3_dator_1440.png')
            finally:
                ctx.close()

            ctx = br.new_context(viewport={'width': 1280, 'height': 900})
            page = ctx.new_page()
            try:
                till_steg3_lahall(page)
                placera_mitten(page, 180.0)
                time.sleep(0.4)
                _b._los_header(page)
                page.screenshot(
                    path=os.path.join(UT, 'steg3_dator_1280.png'),
                    full_page=True)
                print('OK steg3_dator_1280.png')
            finally:
                ctx.close()
        _en_iphone(br)
        br.close()


if __name__ == '__main__':
    main()
