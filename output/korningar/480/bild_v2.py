'''Ta skarmbilder dar canvas med innervagg verkligen syns.'''
import json
import os

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
OUT = '/Users/max/StartKlart/output/e2e_480'

LAHALL = [[0.0, 0.0], [10.6, 0.0], [10.6, 13.7], [0.0, 13.7]]


def _oppna(pw, viewport):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=viewport)
    p = ctx.new_page()
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.route('**/unpkg.com/**', lambda route: route.fulfill(
        status=200, body='', content_type='text/javascript'))
    p.route('**/*tile.openstreetmap.org/**', lambda route: route.fulfill(
        status=200, body='', content_type='image/png'))
    p.goto(URL, wait_until='commit', timeout=15000)
    p.wait_for_function(
        '() => typeof startEldstad === "function"'
        ' && typeof _eldPolygonInat === "function"',
        timeout=15000)
    return br, p


def _satt(p, placement, rg, sidor):
    p.evaluate(
        '(a) => {\n'
        '  startEldstad();\n'
        '  _KUNDFLODE = true;\n'
        '  eldLocalCoords = a.poly;\n'
        '  eldInnerCoords = _eldPolygonInat(a.poly, ELD_INRE_LINJE_M);\n'
        '  eldBW = 10.6; eldBH = 13.7;\n'
        '  eldScale = 40; eldOffX = 40; eldOffY = 40;\n'
        '  eldPlacement = { x: a.px, y: a.py };\n'
        '  eldRiktningGrad = a.rg;\n'
        '  eldRiktningManual = a.rg !== null;\n'
        '  eldZonerSvar = { innervagg_finns:"ja", sidor: a.sidor,\n'
        '                   brannbar:"nej" };\n'
        '  eldWizStep(3); eldDrawCanvas(); eldZonerRender();\n'
        '}',
        {'poly': LAHALL, 'px': placement[0], 'py': placement[1],
         'rg': rg, 'sidor': sidor})
    p.wait_for_timeout(200)


def ta(vp, filnamn, placement, sidor, simulera_bugg=False):
    with sync_playwright() as pw:
        br, p = _oppna(pw, vp)
        try:
            _satt(p, placement, 0.0, sidor)
            if simulera_bugg:
                p.evaluate(
                    '() => { eldInnerCoords = eldLocalCoords.slice();'
                    ' eldDrawCanvas(); }')
                p.wait_for_timeout(150)
            cv = p.locator('#eld-canvas').first
            cv.scroll_into_view_if_needed()
            p.wait_for_timeout(200)
            cv.screenshot(path=os.path.join(OUT, filnamn))
        finally:
            br.close()


def main():
    ta({'width': 1440, 'height': 900}, 'fore_dator.png',
       placement=(0.9, 7.0), sidor=['vanster'], simulera_bugg=True)
    ta({'width': 1440, 'height': 900}, 'efter_dator.png',
       placement=(0.9, 7.0), sidor=['vanster'])
    ta({'width': 390, 'height': 844}, 'efter_iphone.png',
       placement=(0.9, 7.0), sidor=['vanster'])


if __name__ == '__main__':
    main()
