'''Session 378: mat px per meter och eldstadens bredd i canvas-pixlar och
DOM-pixlar vid 1440x900, 1280x900 och 390x844, utzoomat och inzoomat.
Tar aven bilderna i spec HK.'''
import json
import sys

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_RECT10x8 = [[0, 0], [10, 0], [10, 8], [0, 8]]


def _oppna(pw, w, h):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': w, 'height': h})
    p = ctx.new_page()
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.set_default_timeout(60000)
    p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    p.wait_for_function('typeof startEldstad === "function"', timeout=30000)
    return br, p


def _init(p, poly, bw, bh):
    p.evaluate(
        '(a) => {\n'
        '  startEldstad();\n'
        '  _KUNDFLODE = true;\n'
        '  eldLocalCoords = a.poly;\n'
        '  eldInnerCoords = _eldPolygonInat(a.poly, ELD_INRE_LINJE_M);\n'
        '  eldBW = a.bw; eldBH = a.bh;\n'
        '  _eldHelaHusetVy();\n'
        '  eldPlacement = null; eldRiktningGrad = null;\n'
        '  eldRiktningManual = false; eldZonerSvar = {};\n'
        '  eldWizStep(3); eldDrawCanvas();\n'
        '}', {'poly': poly, 'bw': bw, 'bh': bh})
    p.wait_for_timeout(150)


def _placera(p, xm, ym):
    p.evaluate(
        '(a) => {\n'
        '  var cv = document.getElementById("eld-canvas");\n'
        '  var r = cv.getBoundingClientRect();\n'
        '  var cx = eldOffX + a.x * eldScale;\n'
        '  var cy = eldOffY + (eldBH - a.y) * eldScale;\n'
        '  var sx = r.width / cv.width, sy = r.height / cv.height;\n'
        '  cv.dispatchEvent(new MouseEvent("click", {bubbles: true,\n'
        '    clientX: r.left + cx * sx, clientY: r.top + cy * sy}));\n'
        '}', {'x': xm, 'y': ym})
    p.wait_for_timeout(200)


def _mat(p):
    return p.evaluate(r'''() => {
        var cv = document.getElementById('eld-canvas');
        var cR = cv.getBoundingClientRect();
        var sx = cR.width / cv.width;
        return {
            zoom: eldZoom, scale_canvas: eldScale,
            cv_dom_w: cR.width, cv_internal_w: cv.width,
            scale_dom: eldScale * sx,
            eld_canvas_w: 0.6 * eldScale,
            eld_dom_w: 0.6 * eldScale * sx
        };
    }''')


def _ja_framfor_vanster(p):
    p.evaluate(r'''() => {
        var b = document.querySelector('button[data-ifinns=\"ja\"]');
        if (b) b.click();
    }''')
    p.wait_for_timeout(200)
    p.evaluate(r'''() => {
        var fr = document.querySelector('button[data-isida=\"framfor\"]');
        if (fr) fr.click();
        var va = document.querySelector('button[data-isida=\"vanster\"]');
        if (va) va.click();
        var bb = document.querySelector('button[data-ibran=\"ja\"]');
        if (bb) bb.click();
    }''')
    p.wait_for_timeout(200)


def mat_vid(pw, w, h):
    br, p = _oppna(pw, w, h)
    out = {'viewport': [w, h]}
    try:
        _init(p, _RECT10x8, 10, 8)
        out['utzoomat'] = _mat(p)
        _placera(p, 5.0, 4.0)
        out['inzoomat'] = _mat(p)
    finally:
        br.close()
    return out


def main():
    with sync_playwright() as pw:
        rows = []
        for w, h in [(1440, 900), (1280, 900), (390, 844)]:
            rows.append(mat_vid(pw, w, h))

        br, p = _oppna(pw, 1440, 900)
        try:
            _init(p, _RECT10x8, 10, 8)
            cv_el = p.query_selector('#eld-canvas')
            cv_el.scroll_into_view_if_needed()
            p.wait_for_timeout(100)
            p.screenshot(path='output/e2e_378/dator_1440_utzoomat.png',
                         full_page=False)
            _placera(p, 5.0, 4.0)
            p.query_selector('#eld-canvas').scroll_into_view_if_needed()
            p.wait_for_timeout(100)
            p.screenshot(path='output/e2e_378/dator_1440_inzoomat.png',
                         full_page=False)
            _ja_framfor_vanster(p)
            p.evaluate('() => { eldDrawCanvas(); }')
            p.wait_for_timeout(200)
            p.query_selector('#eld-canvas').scroll_into_view_if_needed()
            p.wait_for_timeout(100)
            p.screenshot(
                path='output/e2e_378/dator_1440_inzoomat_innervagg.png',
                full_page=False)
        finally:
            br.close()

        br, p = _oppna(pw, 390, 844)
        try:
            _init(p, _RECT10x8, 10, 8)
            _placera(p, 5.0, 4.0)
            p.query_selector('#eld-canvas').scroll_into_view_if_needed()
            p.wait_for_timeout(100)
            p.screenshot(path='output/e2e_378/iphone_inzoomat.png',
                         full_page=False)
        finally:
            br.close()

    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
