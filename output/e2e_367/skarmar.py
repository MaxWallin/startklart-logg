'''Session 367: tre bilder (iPhone horn-snap, dator vast 0.665 m, PDF plan horn).
Full UI-flode mot localhost:8000, 0160 LAH\u00c4LL 12:9.'''
import io
import json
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


def _till_steg3_lahall(page):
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


def _satt_placering(page, mode, rg):
    # mode: 'horn' = snapp till NW-horn via _eldSnapRektTillInre(-10, 20)
    # mode: 'vast' = cx = 0.3 + 0.665 + 0.5/2 i lokalkoord
    return page.evaluate(
        '(a) => {\n'
        '  _KUNDFLODE = true;\n'
        '  var tx, ty;\n'
        '  if (a.mode === "horn") { tx = -10; ty = eldBH + 20; }\n'
        '  else { tx = 0.3 + 0.665 + 0.25; ty = eldBH / 2; }\n'
        '  eldRiktningGrad = a.rg; eldRiktningManual = true;\n'
        '  var snap = _eldSnapRektTillInre(tx, ty, a.rg);\n'
        '  eldPlacement = { x: snap[0], y: snap[1] };\n'
        '  eldZonerSvar = {};\n'
        '  eldDrawCanvas(); eldZonerRender();\n'
        '  var av4 = eldFyraAvstand(eldPlacement.x, eldPlacement.y,'
        '    eldRiktningGrad);\n'
        '  var pil = Array.from(document.querySelectorAll(".eld-pil-label"))'
        '    .map(e => e.textContent.trim());\n'
        '  var k = document.querySelector("#eld-zoner-fragor '
        '.zq[data-zon=kand]");\n'
        '  var rad = k ? k.innerText.trim() : "";\n'
        '  return {x: eldPlacement.x, y: eldPlacement.y, pil: pil,'
        '          rad: rad, av4: av4};\n'
        '}', {'mode': mode, 'rg': rg})


def _skarmbild_steg3(page, path, w, h):
    page.set_viewport_size({'width': w, 'height': h})
    time.sleep(0.6)
    _b._los_header(page)
    page.screenshot(path=path, full_page=True)
    print('OK ' + os.path.basename(path))


def _hamta_planritning(page, out_path):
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
        print('planritning saknas i zip: %s' % z.namelist())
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

        # iPhone: horn-snap
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        page = ctx.new_page()
        try:
            _till_steg3_lahall(page)
            info = _satt_placering(page, 'horn', 180.0)
            print('iPhone horn:', info)
            _skarmbild_steg3(page, os.path.join(UT, 'steg3_horn_iphone.png'),
                              390, 2000)
        finally:
            ctx.close()

        # Dator: vast 0.665 m
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3_lahall(page)
            info = _satt_placering(page, 'vast', 180.0)
            print('Dator vast:', info)
            _skarmbild_steg3(page, os.path.join(UT, 'steg3_vast_dator.png'),
                              1366, 900)
        finally:
            ctx.close()

        # PDF plan horn via /api/generate/eldstad
        ctx = br.new_context(viewport={'width': 1366, 'height': 900})
        page = ctx.new_page()
        try:
            _till_steg3_lahall(page)
            info = _satt_placering(page, 'horn', 180.0)
            print('PDF horn:', info)
            _hamta_planritning(page, os.path.join(UT, 'plan_horn.png'))
        finally:
            ctx.close()

        br.close()


if __name__ == '__main__':
    main()
