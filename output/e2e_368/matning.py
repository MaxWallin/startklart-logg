'''Session 368: GB2 matning av cv_rect vs ov_rect pa 5 brytpunkter.

Mater: canvas-rect, overlay-rect, flam-centrum, eldstad-rect-centrum,
A-etikett, pil-etiketter. Localhost:8000, 0160 LAH\u00c4LL 12:9.'''
import json
import os
import sys
import time

from playwright.sync_api import sync_playwright

ROT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

import e2e_316 as _b

BASE = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def till_steg3_lahall(page):
    page.goto(BASE, wait_until='domcontentloaded', timeout=60000)
    try:
        page.wait_for_load_state('networkidle', timeout=10000)
    except Exception:
        pass
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', timeout=30000)
    with page.expect_response(
        lambda r: '/api/actions/kommunkrav/0160' in r.url, timeout=30000):
        page.select_option('#eld-kommun', 'T\u00e4by')
    page.fill('#eld-trakt', 'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok')"
        ".classList.contains('hidden')", timeout=60000)
    time.sleep(1)
    page.evaluate('''(function(){
        var onProp = (eldData.byggnader || [])
            .map(function(b, i) { return {b: b, i: i}; })
            .filter(function(x) { return x.b.on_property; });
        onProp.sort(function(a, b) {
            return (b.b.area_kvm || 0) - (a.b.area_kvm || 0); });
        if (onProp.length === 0) return;
        var layers = eldMapLayers || {bldgs: []};
        var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
        _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
    })()''')
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', timeout=60000)
    time.sleep(2)
    _b._valj_contura_i8(page)
    time.sleep(1)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.3)
    page.fill('#eld-montor-firma', 'Testfirma AB')
    for sel, val in [('#eld-montor-namn', 'Test Testsson'),
                      ('#eld-montor-telefon', '0701234567'),
                      ('#eld-montor-epost', 'test@example.com')]:
        if page.is_visible(sel):
            page.fill(sel, val)
    for sel, val in [('#eld-barande-konstruktion', 'betongbjalklag'),
                      ('#eld-forbranningsluft', 'rumsluft')]:
        if page.is_visible(sel):
            page.select_option(sel, val)
    page.evaluate('eldGoToPlacering()')
    page.wait_for_selector('#eldp3.active', timeout=30000)
    time.sleep(1)
    _b._satt_vaningar_och_rum(page, '1', 'Vardagsrum', None)
    page.evaluate(
        '() => document.getElementById("eld-canvas").scrollIntoView('
        '{block: "center"})')
    time.sleep(0.3)


def placera_som_365(page, rg=180.0):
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


def mat_overlay(page):
    return page.evaluate(r'''() => {
        var cv = document.getElementById('eld-canvas');
        var ov = document.getElementById('eld-overlay');
        var cR = cv.getBoundingClientRect();
        var oR = ov.getBoundingClientRect();
        function mittG(sel) {
            var el = document.querySelector(sel);
            if (!el) return null;
            var r = el.getBoundingClientRect();
            return {cx: r.left + r.width / 2, cy: r.top + r.height / 2,
                    w: r.width, h: r.height};
        }
        function pos(sel) {
            var el = document.querySelector(sel);
            if (!el) return null;
            var r = el.getBoundingClientRect();
            return {cx: r.left + r.width / 2, cy: r.top + r.height / 2,
                    text: (el.textContent || '').trim()};
        }
        var pilar = Array.from(document.querySelectorAll('.eld-pil-label'))
            .map(function(e) {
                var r = e.getBoundingClientRect();
                return {cx: r.left + r.width / 2, cy: r.top + r.height / 2,
                        text: (e.textContent || '').trim()};
            });
        var p = eldToCanvas(eldPlacement.x, eldPlacement.y);
        var eldCanvasCx = p[0];
        var eldCanvasCy = p[1];
        var cvScaleX = cR.width / cv.width;
        var cvScaleY = cR.height / cv.height;
        var eldSkarmCx = cR.left + eldCanvasCx * cvScaleX;
        var eldSkarmCy = cR.top + eldCanvasCy * cvScaleY;
        return {
            cv_rect: {left: cR.left, top: cR.top,
                      width: cR.width, height: cR.height},
            ov_rect: {left: oR.left, top: oR.top,
                      width: oR.width, height: oR.height},
            flam: mittG('.eld-eldbl'),
            eld_skarm: {cx: eldSkarmCx, cy: eldSkarmCy},
            a_label: pos('.eld-zbl'),
            pilar: pilar,
            cv_native: {w: cv.width, h: cv.height}
        };
    }''')


def main():
    os.makedirs(UT, exist_ok=True)
    storlekar = [
        ('1440x900_dsf2', 1440, 900, 2.0),
        ('1280x900', 1280, 900, 1.0),
        ('1024x768', 1024, 768, 1.0),
        ('800x600', 800, 600, 1.0),
        ('390x844', 390, 844, 1.0),
    ]
    resultat = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        for namn, w, h, dsf in storlekar:
            ctx = br.new_context(
                viewport={'width': w, 'height': h},
                device_scale_factor=dsf)
            page = ctx.new_page()
            try:
                till_steg3_lahall(page)
                placera_som_365(page, 180.0)
                time.sleep(0.4)
                m = mat_overlay(page)
                resultat[namn] = m
                print(namn + ' = ' + json.dumps(m, indent=2))
            finally:
                ctx.close()
        br.close()
    with open(os.path.join(UT, 'matning.json'), 'w') as f:
        json.dump(resultat, f, indent=2)
    print('skrev ' + os.path.join(UT, 'matning.json'))


if __name__ == '__main__':
    main()
