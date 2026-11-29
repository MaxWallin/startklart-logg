# -*- coding: utf-8 -*-
"""Skarmbilder for 577 — iPhone 375x812, DSF 2, headless."""
import json
import os

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_DIR = os.path.dirname(os.path.abspath(__file__))

_POLY = [[0.0, 0.0], [12.4, 0.0], [12.4, 8.7], [0.0, 8.7]]


def _init(p):
    p.evaluate(
        '(args) => {\n'
        '  startEldstad();\n'
        '  _KUNDFLODE = true;\n'
        '  eldData = {byggnader: [{on_property: true, area_kvm: 100,\n'
        '    coords_sweref: args.poly.map(function(c) {\n'
        '      return [c[0] + 100000, c[1] + 200000]; }),\n'
        '    center: [59.44, 18.07]}]};\n'
        '  eldLocalCoords = args.poly;\n'
        '  eldInnerCoords = _eldPolygonInat(args.poly, ELD_INRE_LINJE_M);\n'
        '  eldBW = 12.4; eldBH = 8.7;\n'
        '  _eldHelaHusetVy();\n'
        '  eldPlacement = {x: 6.2, y: 2.5};\n'
        '  eldGenomforing = {x: 6.2, y: 2.5};\n'
        '  eldGenomfrVal = "ja";\n'
        '  eldRiktningGrad = 0;\n'
        '  eldRiktningManual = true;\n'
        '  eldZonerSvar = {innervagg_finns: "nej"};\n'
        '  eldWizStep(3); eldDrawCanvas();\n'
        '}', {'poly': _POLY})
    p.wait_for_timeout(200)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 375, 'height': 812},
                             device_scale_factor=2)
        p = ctx.new_page()
        p.route('**/api/mejl/status', lambda route: route.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': False, 'kundflode': True})))
        p.route('**/api/actions/kommunkrav/**', lambda route: route.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({
                'fasad_text': 'fasadritning',
                'fasadritning_niva_per_rokkanal': {
                    'befintlig': 'ingen', 'invandig': 'ingen',
                    'utanpaliggande': 'ingen'
                }
            })))
        p.goto(_URL, wait_until='networkidle')
        _init(p)

        # 1) genomforingssteget med Ja valt
        p.evaluate("() => { eldStep3Next(); }")
        p.wait_for_timeout(300)
        p.evaluate("() => { eldGenomfrSet('ja'); }")
        p.wait_for_timeout(200)
        p.screenshot(path=os.path.join(_DIR, '1_steg4_ja.png'), full_page=True)

        # 2) Nej med genomforing 1,5 m mot nordost
        p.evaluate(
            '() => {\n'
            '  eldGenomfrSet("nej");\n'
            '  var d = 1.5 / Math.SQRT2;\n'
            '  eldGenomforing = {x: eldPlacement.x + d,\n'
            '                     y: eldPlacement.y + d};\n'
            '  _eldAmattUppdatera();\n'
            '  eldDrawCanvasG();\n'
            '}')
        p.wait_for_timeout(200)
        p.screenshot(path=os.path.join(_DIR, '2_steg4_nej_15m.png'),
                      full_page=True)

        # 3) eldstadssteget utan genomforingsdelen
        p.evaluate("() => { eldWizStep(3); }")
        p.wait_for_timeout(300)
        p.screenshot(path=os.path.join(_DIR, '3_steg3_utan_genomforing.png'),
                      full_page=True)

        br.close()


if __name__ == '__main__':
    main()
