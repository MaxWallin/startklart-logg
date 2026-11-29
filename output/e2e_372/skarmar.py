'''Session 372: PDF-planritningar for 0160 LAHALL 12:9 (fem fall) och
0117 MARGRETELUND 13:4 (ett fall). Full UI-flode mot localhost:8000.'''
import io
import os
import sys
import time
import zipfile

import pymupdf
from playwright.sync_api import sync_playwright

ROT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROT, 'scripts'))
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location(
    'e369_skarmar', os.path.join(ROT, 'output', 'e2e_369', 'skarmar.py'))
_e369 = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_e369)
_till_lahall = _e369._till_steg3_lahall
_hamta = _e369._hamta_planritning
import e2e_316 as _b

BASE = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def _till_steg3_margret(page):
    page.goto(BASE, wait_until='domcontentloaded', timeout=60000)
    try:
        page.wait_for_load_state('networkidle', timeout=10000)
    except Exception:
        pass
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', timeout=30000)
    with page.expect_response(
        lambda r: '/api/actions/kommunkrav/0117' in r.url, timeout=30000):
        page.select_option('#eld-kommun', '\u00d6ster\u00e5ker')
    page.fill('#eld-trakt', 'MARGRETELUND')
    page.fill('#eld-nummer', '13:4')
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
    _b._satt_vaningar_och_rum(page, '2', 'Vardagsrum', 'Sovrum')
    page.evaluate(
        '() => document.getElementById("eld-canvas").scrollIntoView('
        '{block: "center"})')
    time.sleep(0.3)


def _satt_pos(page, cx, cy, rg, sidor, finns='nej'):
    return page.evaluate(
        '(a) => {\n'
        '  _KUNDFLODE = true;\n'
        '  eldRiktningGrad = a.rg; eldRiktningManual = true;\n'
        '  var snap = _eldSnapRektTillInre(a.cx, a.cy, a.rg);\n'
        '  eldPlacement = { x: snap[0], y: snap[1] };\n'
        '  eldZonerSvar = { innervagg_finns: a.finns, sidor: a.sidor,\n'
        '    brannbar: a.sidor.length > 0 ? "ja" : "" };\n'
        '  eldDrawCanvas(); eldZonerRender();\n'
        '  return {x: eldPlacement.x, y: eldPlacement.y};\n'
        '}', {'cx': cx, 'cy': cy, 'rg': rg, 'sidor': sidor,
               'finns': finns})


def main():
    os.makedirs(UT, exist_ok=True)
    fall_lahall = [
        ('plan_mitt.png', 5.3, 6.85, 0.0, [], 'nej'),
        ('plan_horn.png', 0.9, 11.5, 150.0, [], 'nej'),
        ('plan_notch.png', 1.3, 10.0, 191.5, [], 'nej'),
        ('plan_mitt_fv.png', 5.3, 6.85, 0.0, ['framfor', 'vanster'], 'ja'),
        ('plan_horn_v.png', 0.9, 11.5, 150.0, ['vanster'], 'ja'),
    ]
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        for fil, cx, cy, rg, sidor, finns in fall_lahall:
            ctx = br.new_context(viewport={'width': 1440, 'height': 900})
            page = ctx.new_page()
            try:
                _till_lahall(page)
                info = _satt_pos(page, cx, cy, rg, sidor, finns)
                print('%s: %s' % (fil, info))
                _hamta(page, os.path.join(UT, fil))
            finally:
                ctx.close()
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3_margret(page)
            info = _satt_pos(page, 8.5, 8.05, 0.0, [], 'nej')
            print('plan_0117_mitt.png: %s' % info)
            _hamta(page, os.path.join(UT, 'plan_0117_mitt.png'))
        finally:
            ctx.close()
        br.close()


if __name__ == '__main__':
    main()
