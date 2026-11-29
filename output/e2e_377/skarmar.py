# -*- coding: utf-8 -*-
'''Session 377: fem bilder (steg 3 dator + iPhone Ja, tre PDF-planritningar).
Mot localhost:8000, 0160 LAH\u00c4LL 12:9.'''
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

import e2e_316 as _b

BASE = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def _till_steg3(page):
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


def _satt_mitt_svara(page, finns='nej', sidor=None):
    sidor = sidor or []
    return page.evaluate(
        '(a) => {\n'
        '  _KUNDFLODE = true;\n'
        '  var cx = eldBW / 2, cy = eldBH / 2;\n'
        '  eldRiktningGrad = 0.0; eldRiktningManual = true;\n'
        '  var snap = _eldSnapRektTillInre(cx, cy, 0.0);\n'
        '  eldPlacement = { x: snap[0], y: snap[1] };\n'
        '  eldZonerSvar = { innervagg_finns: a.finns, sidor: a.sidor,\n'
        '    brannbar: a.finns === "ja" ? "ja" : "" };\n'
        '  eldDrawCanvas(); eldZonerRender();\n'
        '  return { x: eldPlacement.x, y: eldPlacement.y };\n'
        '}', {'finns': finns, 'sidor': sidor})


def _satt_horn(page):
    return page.evaluate(
        '''() => {
            _KUNDFLODE = true;
            eldRiktningManual = false;
            var inner = eldInnerCoords || eldLocalCoords;
            var minx = inner[0][0], miny = inner[0][1];
            inner.forEach(function(c){
                if (c[0] < minx) minx = c[0];
                if (c[1] < miny) miny = c[1];
            });
            var cx = minx + 0.9, cy = miny + 0.9;
            var snap = _eldSnapRektTillInre(cx, cy, 0.0);
            eldPlacement = { x: snap[0], y: snap[1] };
            eldZonerSvar = { innervagg_finns: 'nej', sidor: [], brannbar: '' };
            eldDrawCanvas(); eldZonerRender();
            return { x: eldPlacement.x, y: eldPlacement.y };
        }''')


def _skarm(page, path, w, h):
    page.set_viewport_size({'width': w, 'height': h})
    time.sleep(0.6)
    _b._los_header(page)
    page.screenshot(path=path, full_page=True)
    print('OK ' + os.path.basename(path))


def _hamta_pdf(page, out_path):
    page.evaluate('_KUNDFLODE = false;')
    with page.expect_response(
        lambda r: '/api/generate/eldstad' in r.url, timeout=180000) as rinfo:
        page.evaluate('eldStep3Next()')
        time.sleep(1)
        fasad_aktiv = page.evaluate(
            '() => document.getElementById("eldp4f") '
            '&& document.getElementById("eldp4f").classList.contains("active")')
        if fasad_aktiv:
            page.evaluate(
                "eldTakformSelect('sadeltak', document.querySelector("
                "\"#eld-takform-grid .takform-card[data-value='sadeltak']\"))")
            time.sleep(0.3)
            page.evaluate('eldFasadStegNext()')
    resp = rinfo.value
    print('generate status=%d' % resp.status)
    if resp.status != 200:
        print('fel body: ' + resp.body()[:800].decode(
            'utf-8', errors='replace'))
        return
    meta = resp.json()
    run_id = meta.get('run_id')
    zip_rel = meta.get('zip') or ''
    zip_name = os.path.basename(zip_rel)
    print('run_id=%s zip=%s' % (run_id, zip_name))
    r = page.request.get(BASE + '/files/' + run_id + '/' + zip_name)
    print('zip status=%d bytes=%d' % (r.status, len(r.body())))
    if r.status != 200:
        return
    z = zipfile.ZipFile(io.BytesIO(r.body()))
    plan_name = None
    for n in z.namelist():
        if 'Planritning' in n:
            plan_name = n
            break
    if not plan_name:
        print('planritning saknas: %s' % z.namelist())
        return
    pdf_bytes = z.read(plan_name)
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(out_path)
    print('skrev %s (%d bytes)' % (out_path, os.path.getsize(out_path)))


def main():
    os.makedirs(UT, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')

        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3(page)
            _satt_mitt_svara(page, 'nej')
            _skarm(page, os.path.join(UT, 'steg3_dator.png'), 1440, 900)
        finally:
            ctx.close()

        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        page = ctx.new_page()
        try:
            _till_steg3(page)
            _satt_mitt_svara(page, 'ja', ['framfor'])
            _skarm(page, os.path.join(UT, 'steg3_iphone_ja.png'), 390, 2000)
        finally:
            ctx.close()

        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3(page)
            _satt_mitt_svara(page, 'nej')
            _hamta_pdf(page, os.path.join(UT, 'plan_mitt.png'))
        finally:
            ctx.close()

        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3(page)
            _satt_horn(page)
            _hamta_pdf(page, os.path.join(UT, 'plan_horn.png'))
        finally:
            ctx.close()

        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3(page)
            _satt_mitt_svara(page, 'ja', ['framfor', 'vanster'])
            _hamta_pdf(page, os.path.join(UT, 'plan_fv.png'))
        finally:
            ctx.close()

        br.close()


if __name__ == '__main__':
    main()
