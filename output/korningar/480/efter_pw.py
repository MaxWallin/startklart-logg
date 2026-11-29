'''Session 480 efter: verifierar att _eldKlippSegmentTillInre klipper
innervagg-segmentet sa att det inte gar utanfor inre polygonen. Sparar
bilder efter_dator.png och efter_iphone.png.'''
import json
import os

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
OUT = '/Users/max/StartKlart/output/e2e_480'
os.makedirs(OUT, exist_ok=True)

LAHALL = [[0.0, 0.0], [10.6, 0.0], [10.6, 13.7], [0.0, 13.7]]


def _oppna(pw, viewport):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=viewport)
    p = ctx.new_page()
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.goto(URL, wait_until='networkidle')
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
        '  eldZonerSvar = { innervagg_finns: "ja", sidor: a.sidor,\n'
        '                   brannbar: "nej" };\n'
        '  eldWizStep(3); eldDrawCanvas(); eldZonerRender();\n'
        '}',
        {'poly': LAHALL, 'px': placement[0], 'py': placement[1],
         'rg': rg, 'sidor': sidor})
    p.wait_for_timeout(200)


def _klipp(p, sidor):
    return p.evaluate(
        '(sidor) => {\n'
        '  var rg = _eldRiktningForMatning(eldPlacement.x,\n'
        '                                  eldPlacement.y, eldRiktningGrad);\n'
        '  return sidor.map(function(s) {\n'
        '    var seg = _eldInnervaggSegment(eldPlacement.x,\n'
        '                                   eldPlacement.y, rg, s);\n'
        '    var subs = _eldKlippSegmentTillInre(seg.x0, seg.y0,\n'
        '                                        seg.x1, seg.y1);\n'
        '    var alla_inne = subs.every(function(sub) {\n'
        '      return eldPtInInner(sub[0], sub[1])\n'
        '          && eldPtInInner(sub[2], sub[3]);\n'
        '    });\n'
        '    return { sida: s, subs: subs, alla_inne: alla_inne };\n'
        '  });\n'
        '}', sidor)


def kor_vp(vp, filnamn):
    with sync_playwright() as pw:
        br, p = _oppna(pw, vp)
        try:
            _satt(p, (3.0, 0.9), 0.0, ['vanster'])
            data = _klipp(p, ['vanster'])
            p.screenshot(path=os.path.join(OUT, filnamn), full_page=False)
            return data
        finally:
            br.close()


def main():
    r_dator = kor_vp({'width': 1440, 'height': 900}, 'efter_dator.png')
    r_iphone = kor_vp({'width': 390, 'height': 844}, 'efter_iphone.png')
    print(json.dumps({'dator': r_dator, 'iphone': r_iphone}, indent=2))


if __name__ == '__main__':
    main()
