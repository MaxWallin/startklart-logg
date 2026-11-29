'''Session 528b: skarmdumpar fran steg 3 (iphone + dator)
med knappraden samt planritning (PNG) med innervagg_avstand_m=0,65.
Kor via riktigt flode mot localhost:8000 (server + playwright).
'''
import hashlib
import json
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

import pymupdf
from shapely.geometry import Polygon
from playwright.sync_api import sync_playwright

from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
)


_URL = 'http://localhost:8000'


def _start_eldstad(p, kundflode=True):
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': (not kundflode),
                         'kundflode': kundflode})))
    p.goto(_URL, wait_until='domcontentloaded')
    p.evaluate('''(args) => {
        startEldstad();
        _KUNDFLODE = args.kf;
        document.getElementById('eldp3').className = 'wiz-panel active';
        eldLocalCoords = [[0,0],[12.4,0],[12.4,8.7],[0,8.7]];
        eldBW = 12.4; eldBH = 8.7;
        eldInnerCoords = [[0.3,0.3],[12.1,0.3],[12.1,8.4],[0.3,8.4]];
        _eldHelaHusetVy();
        eldPlacement = { x: 2.0, y: 4.35 };
        eldRiktningGrad = 0.0;
        eldZonerSvar = { innervagg_finns: '', sidor: [], brannbar: '',
                         innervagg_avstand_m: {} };
        eldDrawCanvas();
        eldZonerRender();
    }''', {'kf': kundflode})
    p.evaluate("() => { document.querySelector("
               "'[data-ifinns=\"ja\"]').click(); }")
    p.evaluate("() => { document.querySelector("
               "'[data-isida=\"framfor\"]').click(); }")
    for _ in range(3):
        p.evaluate("() => { document.querySelector("
                   "'[data-iavst-plus=\"framfor\"]').click(); }")


def _skott(sokvag, w, h):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': w, 'height': h})
        p = ctx.new_page()
        _start_eldstad(p, kundflode=True)
        panel = p.locator('#eld-zoner-panel')
        panel.scroll_into_view_if_needed()
        panel.screenshot(path=sokvag)
        print('skrev', sokvag)
        br.close()


def _planritning_png(sokvag):
    poly = Polygon([(0, 0), (12.4, 0), (12.4, 8.7), (0, 8.7)])
    vgs = {'riktning_grad': 0.0,
           'innervagg_finns': 'ja',
           'sidor': ['framfor'], 'brannbar': 'nej',
           'innervagg_avstand_m': {'framfor': 0.65}}
    pdfp = os.path.join(HAR, '_plan_0_65.pdf')
    out, skala, paper = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(2.0, 4.35),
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
        pix = page.get_pixmap(dpi=150)
        pix.save(sokvag)
    d.close()
    h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    print('sha256(PDF):', h)
    print('skrev', sokvag)


def _lahall_f(sokvag):
    poly = Polygon([(0, 0), (10.6, 0), (10.6, 13.7), (0, 13.7)])
    vgs = {'riktning_grad': 0.0,
           'innervagg_finns': 'ja',
           'sidor': ['framfor'], 'brannbar': 'nej',
           'innervagg_avstand_m': {'framfor': 0.80}}
    pdfp = os.path.join(HAR, '_lahall_0_80.pdf')
    out, skala, paper = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(1.5, 10.0),
        trakt='LAH\u00c4LL', block='12', enhet='9',
        output_path=pdfp, rumsnamn='Vardagsrum', vaggsvar=vgs)
    print('skrev', out, 'skala=1:%d papper=%s' % (skala, paper))
    d = pymupdf.open(out)
    for i, page in enumerate(d):
        txt = page.get_text()
        print('--- LAHALL sida %d ---' % (i + 1))
        for line in txt.split('\n'):
            if line.strip():
                print(repr(line))
        pix = page.get_pixmap(dpi=150)
        pix.save(sokvag)
    d.close()
    print('skrev', sokvag)


def main():
    _skott(os.path.join(HAR, 'steg3_knapprad_iphone.png'), 390, 844)
    _skott(os.path.join(HAR, 'steg3_knapprad_dator.png'), 1440, 900)
    _planritning_png(os.path.join(HAR, 'planritning_0_65_framfor.png'))
    _lahall_f(os.path.join(HAR, 'planritning_lahall_12_9_framfor_0_80.png'))


if __name__ == '__main__':
    main()
