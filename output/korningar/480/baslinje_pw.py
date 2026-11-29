'''Session 480 baslinje: reproducera innervagg som gar genom ytterwagg.
LAHALL 12:9 (0160), rektangel 10.6 x 13.7. Eldstad placerad nara bottenkant
(y=0.5) med sida='vanster' -> perpendikular segment i y-riktning gar
utanfor inre polygonen (y<0).'''
import json
import os
import sys
import urllib.request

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


def _segment_och_poly(p):
    return p.evaluate(
        '() => {\n'
        '  var a = eldZonerSvar;\n'
        '  var rg = _eldRiktningForMatning(eldPlacement.x,\n'
        '                                   eldPlacement.y, eldRiktningGrad);\n'
        '  var segs = (a.sidor||[]).map(function(s) {\n'
        '    return { sida: s,\n'
        '             seg: _eldInnervaggSegment(eldPlacement.x,\n'
        '                                      eldPlacement.y, rg, s) };\n'
        '  });\n'
        '  return { inner: eldInnerCoords, segs: segs };\n'
        '}')


def _pt_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi)
                                        / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def main():
    with sync_playwright() as pw:
        br, p = _oppna(pw, {'width': 1440, 'height': 900})
        try:
            _satt(p, (3.0, 0.9), 0.0, ['vanster'])
            data = _segment_och_poly(p)
            inner = data['inner']
            rapport = []
            for row in data['segs']:
                seg = row['seg']
                if seg is None:
                    continue
                e0 = (seg['x0'], seg['y0'])
                e1 = (seg['x1'], seg['y1'])
                in0 = _pt_in_poly(e0[0], e0[1], inner)
                in1 = _pt_in_poly(e1[0], e1[1], inner)
                rapport.append({
                    'sida': row['sida'],
                    'e0': e0, 'in0': in0,
                    'e1': e1, 'in1': in1})
            p.screenshot(path=os.path.join(OUT, 'fore_dator.png'),
                         full_page=False)
            print(json.dumps({'rapport': rapport,
                              'inner_bbox_y': [min(y for _, y in inner),
                                               max(y for _, y in inner)]},
                             indent=2))
        finally:
            br.close()


if __name__ == '__main__':
    main()
