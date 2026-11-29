'''Session 356 skarmbilder: steg 3 + planritning (nej, ja).'''
import json
import os
import tempfile
import urllib.request

from playwright.sync_api import sync_playwright
from shapely.geometry import Polygon

from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
)

_URL = 'http://localhost:8000'
_OUT = os.path.dirname(os.path.abspath(__file__))
_RECT = [[0, 0], [12, 0], [12, 9], [0, 9]]


def _oppna(pw, viewport):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=viewport)
    p = ctx.new_page()
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.route('**/unpkg.com/**',
            lambda route: route.fulfill(status=204, body=''))
    p.route('**/tile.openstreetmap.org/**',
            lambda route: route.fulfill(status=204, body=''))
    p.goto(_URL, wait_until='domcontentloaded', timeout=15000)
    p.wait_for_timeout(300)
    return br, p


def _satt(p, placement=(6.0, 4.5), rg=None):
    p.evaluate(
        '(args) => {\n'
        '  startEldstad();\n'
        '  _KUNDFLODE = true;\n'
        '  eldLocalCoords = args.poly;\n'
        '  eldInnerCoords = _eldPolygonInat(args.poly, ELD_INRE_LINJE_M);\n'
        '  eldBW = 12; eldBH = 9;\n'
        '  eldScale = 25; eldOffX = 40; eldOffY = 40;\n'
        '  eldPlacement = { x: args.p[0], y: args.p[1] };\n'
        '  eldRiktningGrad = args.rg;\n'
        '  eldRiktningManual = args.rg !== null;\n'
        '  eldZonerSvar = {};\n'
        '  eldWizStep(3);\n'
        '  eldDrawCanvas();\n'
        '  eldZonerRender();\n'
        '}', {'p': list(placement), 'rg': rg, 'poly': _RECT})
    p.wait_for_timeout(200)


def skarmbild_dator():
    with sync_playwright() as pw:
        br, p = _oppna(pw, {'width': 1280, 'height': 900})
        try:
            _satt(p, (6.0, 4.5))
            p.evaluate(
                '() => document.getElementById("eld-zoner-panel")'
                '.scrollIntoView({block:"center"})')
            p.wait_for_timeout(100)
            p.screenshot(path=os.path.join(_OUT, 'steg3_omrade_dator.png'),
                         full_page=True)
        finally:
            br.close()


def skarmbild_iphone():
    with sync_playwright() as pw:
        br, p = _oppna(pw, {'width': 390, 'height': 844})
        try:
            _satt(p, (6.0, 4.5))
            p.evaluate(
                '() => document.getElementById("eld-zoner-panel")'
                '.scrollIntoView({block:"center"})')
            p.wait_for_timeout(100)
            p.screenshot(path=os.path.join(_OUT, 'steg3_omrade_iphone.png'),
                         full_page=True)
            p.evaluate('() => _eldSetInnervFinns("ja")')
            p.wait_for_timeout(80)
            p.evaluate('() => _eldToggleInnervSida("framfor")')
            p.wait_for_timeout(80)
            p.evaluate('() => _eldToggleInnervSida("vanster")')
            p.wait_for_timeout(80)
            p.evaluate('() => _eldSetInnervBrannbar("ja")')
            p.wait_for_timeout(80)
            p.evaluate(
                '() => document.getElementById("eld-zoner-panel")'
                '.scrollIntoView({block:"center"})')
            p.wait_for_timeout(100)
            p.screenshot(path=os.path.join(_OUT, 'steg3_ja_hall_iphone.png'),
                         full_page=True)
            _satt(p, (0.55, 7.0), rg=180.0)
            p.evaluate(
                '() => document.getElementById("eld-zoner-panel")'
                '.scrollIntoView({block:"center"})')
            p.wait_for_timeout(100)
            p.screenshot(path=os.path.join(_OUT,
                                            'steg3_invid_yttervagg_iphone.png'),
                         full_page=True)
        finally:
            br.close()


def planritning_nej():
    poly = Polygon([(0.0, 0.0), (12.0, 0.0), (12.0, 9.0), (0.0, 9.0)])
    out = os.path.join(_OUT, 'planritning_nej.pdf')
    outp, _, _ = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(6.0, 4.5), trakt='T', block='1', enhet='2',
        output_path=out, rumsnamn='K\u00f6k',
        vaggsvar={'riktning_grad': 270.0,
                  'innervagg_finns': 'nej', 'sidor': [], 'brannbar': '',
                  'ytterv_material': ''})
    import pymupdf
    doc = pymupdf.open(outp)
    pix = doc[0].get_pixmap(dpi=150)
    pix.save(os.path.join(_OUT, 'planritning_nej.png'))


def planritning_ja():
    poly = Polygon([(0.0, 0.0), (12.0, 0.0), (12.0, 9.0), (0.0, 9.0)])
    out = os.path.join(_OUT, 'planritning_ja.pdf')
    outp, _, _ = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(6.0, 4.5), trakt='T', block='1', enhet='2',
        output_path=out, rumsnamn='K\u00f6k',
        vaggsvar={'riktning_grad': 270.0,
                  'innervagg_finns': 'ja',
                  'sidor': ['framfor', 'vanster'],
                  'brannbar': 'ja', 'ytterv_material': ''})
    import pymupdf
    doc = pymupdf.open(outp)
    pix = doc[0].get_pixmap(dpi=150)
    pix.save(os.path.join(_OUT, 'planritning_ja.png'))


if __name__ == '__main__':
    try:
        urllib.request.urlopen(_URL + '/health', timeout=2)
        skarmbild_dator()
        skarmbild_iphone()
    except Exception as e:
        print('server ej uppe:', e)
    planritning_nej()
    planritning_ja()
    print('KLART')
