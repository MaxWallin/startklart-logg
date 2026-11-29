"""Skarmbilder for session 580 (375x812, dsf 2, full sida).

Kors mot localhost:8000 (MEJL_TRANSPORT=mock). Mockar Lahall 12:9 i JS.
"""
import json
import os

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
OUT = os.path.join(os.path.dirname(__file__), 'bilder')

_LAHALL_POLY = [[0.0, 0.0], [12.4, 0.0], [12.4, 8.7], [0.0, 8.7]]
_LAHALL_BW = 12.4
_LAHALL_BH = 8.7


def _oppna(pw):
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
    p.goto(URL, wait_until='networkidle')
    return br, p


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
        '  eldBW = args.bw; eldBH = args.bh;\n'
        '  _eldHelaHusetVy();\n'
        '  eldPlacement = {x: 6.2, y: 2.5};\n'
        '  eldGenomforing = {x: 6.2, y: 2.5};\n'
        '  eldGenomfrVal = "ja";\n'
        '  eldRiktningGrad = 0;\n'
        '  eldRiktningManual = true;\n'
        '  eldZonerSvar = {innervagg_finns: "nej"};\n'
        '  eldWizStep(3); eldDrawCanvas();\n'
        '}', {'poly': _LAHALL_POLY, 'bw': _LAHALL_BW, 'bh': _LAHALL_BH})
    p.wait_for_timeout(300)


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as pw:
        br, p = _oppna(pw)
        _init(p)
        p.screenshot(path=os.path.join(OUT, '1_steg3.png'), full_page=True)
        p.evaluate("() => { eldStep3Next(); }")
        p.wait_for_timeout(300)
        p.screenshot(path=os.path.join(OUT, '2_genomforing_ja.png'),
                     full_page=True)
        p.evaluate(
            '() => {\n'
            '  eldGenomfrSet("nej");\n'
            '  var nx = eldPlacement.x + 1.5 / Math.SQRT2;\n'
            '  var ny = eldPlacement.y + 1.5 / Math.SQRT2;\n'
            '  eldGenomforing = {x: nx, y: ny};\n'
            '  _eldAmattUppdatera();\n'
            '  eldDrawCanvasG();\n'
            '}')
        p.wait_for_timeout(200)
        p.screenshot(path=os.path.join(OUT, '3_genomforing_nej_15m_nordost.png'),
                     full_page=True)
        br.close()


if __name__ == '__main__':
    main()
