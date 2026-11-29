'''Session 383: presentationsbilder lokalt till motet 2026-11-05.
Bygger pa output/e2e_377/skarmar.py och scripts/e2e_316.py. Hamtar
pres_steg1_dator, pres_steg2_dator, pres_steg3_dator, pres_steg3_innervagg_dator,
pres_steg4_fasad_dator, pres_sista_sidan_dator, pres_steg3_iphone och ur zip-filen
pres_planritning.png, pres_situationsplan.png, pres_fasadritning.png.
Mot localhost:8000 med KUNDFLODE=1. Chrome headless, deviceScaleFactor 2 pa dator.
'''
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


def _los_header(page):
    page.add_style_tag(content=(
        'header, .header, .site-header, .topbar, .brand-header, '
        'nav, .nav, .navbar { position: static !important; '
        'top: auto !important; }'
    ))


def _starta(pw, viewport, scale=1):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(
        viewport=viewport, device_scale_factor=scale)
    page = ctx.new_page()
    page.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    page.set_default_timeout(60000)
    return br, ctx, page


def _till_steg1_efter_sok(page):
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
    page.click(
        '#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    time.sleep(0.4)


def _till_steg2_contura_forsta(page):
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', timeout=60000)
    time.sleep(1)
    page.wait_for_selector(
        '#eld-brand-grid .brand-card', timeout=20000)
    time.sleep(0.4)
    page.evaluate('''
        var cards = document.querySelectorAll('#eld-brand-grid .brand-card');
        for (var i = 0; i < cards.length; i++) {
            if (cards[i].textContent.trim().indexOf('Contura') !== -1) {
                cards[i].click(); break;
            }
        }
    ''')
    page.wait_for_selector(
        '#eld-mod-sel optgroup', state='attached', timeout=20000)
    time.sleep(0.6)
    page.evaluate('''
        var sel = document.getElementById('eld-mod-sel');
        for (var i = 0; i < sel.options.length; i++) {
            if (sel.options[i].value !== '') {
                sel.value = sel.options[i].value;
                sel.dispatchEvent(new Event('change'));
                break;
            }
        }
    ''')
    time.sleep(0.5)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.3)
    page.fill('#eld-montor-firma', 'Testfirma AB')
    rr = page.evaluate('''() => {
        var w = document.getElementById('eld-rokror-wrap');
        var inp = document.getElementById('eld-rokror-diam');
        return {
            wrap_visible: w && w.style.display !== 'none',
            val: inp ? inp.value : null
        };
    }''')
    if rr.get('wrap_visible') and not rr.get('val'):
        page.evaluate(
            "var b = document.querySelector("
            "'#eld-rokror-seg .seg-btn[data-value=\"annat\"]');"
            "if (b) b.click();")
        time.sleep(0.3)
        page.fill('#eld-rokror-diam', '150')
        page.evaluate(
            "document.getElementById('eld-rokror-diam').dispatchEvent("
            "new Event('input'))")
        time.sleep(0.3)
    for sel, val in [('#eld-barande-konstruktion', 'betongbjalklag'),
                      ('#eld-forbranningsluft', 'rumsluft')]:
        if page.is_visible(sel):
            page.select_option(sel, val)
    time.sleep(0.3)


def _till_steg3_centrerad(page, finns='nej', sidor=None):
    sidor = sidor or []
    page.evaluate('eldGoToPlacering()')
    page.wait_for_selector('#eldp3.active', timeout=30000)
    time.sleep(1)
    _b._satt_vaningar_och_rum(page, '1', 'Vardagsrum', None)
    page.evaluate(
        '() => document.getElementById("eld-canvas").scrollIntoView('
        '{block: "center"})')
    time.sleep(0.3)
    page.evaluate(
        '(a) => {\n'
        '  _KUNDFLODE = true;\n'
        '  var cx = eldBW / 2, cy = eldBH / 2;\n'
        '  eldRiktningGrad = 0.0; eldRiktningManual = true;\n'
        '  var snap = _eldSnapRektTillInre(cx, cy, 0.0);\n'
        '  eldPlacement = { x: snap[0], y: snap[1] };\n'
        '  eldZonerSvar = { innervagg_finns: a.finns, sidor: a.sidor,\n'
        '    brannbar: a.finns === "ja" ? "ja" : "" };\n'
        '  _eldZoomVid(eldPlacement.x, eldPlacement.y);\n'
        '  eldDrawCanvas(); eldZonerRender();\n'
        '}', {'finns': finns, 'sidor': sidor})
    time.sleep(0.5)


def _till_fasad(page):
    page.evaluate('eldStep3Next()')
    page.wait_for_selector('#eldp4f.active', timeout=20000)
    time.sleep(0.8)
    page.evaluate(
        "eldTakformSelect('sadeltak', document.querySelector("
        "\"#eld-takform-grid .takform-card[data-value='sadeltak']\"))")
    time.sleep(0.6)
    page.wait_for_function('''() => {
        var img = document.querySelector(
            '#eld-fasad-forhandsvisning img, img#eld-fasad-fv-img');
        if (!img) img = document.querySelector('#eld-fasad-fv img');
        if (!img) {
            var all = document.querySelectorAll('img');
            for (var i = 0; i < all.length; i++) {
                if (all[i].alt && all[i].alt.indexOf(
                        'rhandsvisning fasadritning') !== -1) {
                    img = all[i]; break;
                }
            }
        }
        return img && img.complete && img.naturalWidth > 0;
    }''', timeout=30000)
    time.sleep(0.4)


def _generera_och_hamta_zip(page):
    with page.expect_response(
        lambda r: '/api/generate/eldstad' in r.url,
        timeout=180000) as rinfo:
        page.evaluate('eldFasadStegNext()')
    resp = rinfo.value
    print('generate status=%d' % resp.status)
    meta = resp.json()
    page.wait_for_selector('#eldp4.active', timeout=30000)
    time.sleep(1.2)
    run_id = meta.get('run_id')
    zip_rel = meta.get('zip') or ''
    zip_name = os.path.basename(zip_rel)
    r = page.request.get(BASE + '/files/' + run_id + '/' + zip_name)
    print('zip status=%d bytes=%d' % (r.status, len(r.body())))
    return r.body()


def _skarm(page, path, full=True):
    _los_header(page)
    page.screenshot(path=path, full_page=full)
    print('OK ' + os.path.basename(path))


def _rendera_pdf(zip_bytes, inne_namn, ut_namn):
    z = zipfile.ZipFile(io.BytesIO(zip_bytes))
    match = [n for n in z.namelist() if inne_namn in n]
    if not match:
        print('MISS ' + inne_namn + ': ' + str(z.namelist()))
        return
    pdf_bytes = z.read(match[0])
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(os.path.join(UT, ut_namn))
    print('skrev ' + ut_namn + ' (' + str(
        os.path.getsize(os.path.join(UT, ut_namn))) + ' bytes)')


def kor_dator():
    with sync_playwright() as pw:
        br, ctx, page = _starta(pw, {'width': 1440, 'height': 900}, scale=2)
        try:
            _till_steg1_efter_sok(page)
            _skarm(page, os.path.join(UT, 'pres_steg1_dator.png'))

            _till_steg2_contura_forsta(page)
            _skarm(page, os.path.join(UT, 'pres_steg2_dator.png'))

            _till_steg3_centrerad(page, 'nej')
            _skarm(page, os.path.join(UT, 'pres_steg3_dator.png'))

            page.evaluate(
                '(a) => {\n'
                '  _KUNDFLODE = true;\n'
                '  eldZonerSvar = { innervagg_finns: "ja", sidor: a.sidor,\n'
                '    brannbar: "ja" };\n'
                '  _eldZoomVid(eldPlacement.x, eldPlacement.y);\n'
                '  eldDrawCanvas(); eldZonerRender();\n'
                '}', {'sidor': ['framfor']})
            time.sleep(0.4)
            _skarm(page, os.path.join(UT, 'pres_steg3_innervagg_dator.png'))

            _till_fasad(page)
            _skarm(page, os.path.join(UT, 'pres_steg4_fasad_dator.png'))

            zip_bytes = _generera_och_hamta_zip(page)
            _skarm(page, os.path.join(UT, 'pres_sista_sidan_dator.png'))
            _rendera_pdf(zip_bytes, '2_Planritning', 'pres_planritning.png')
            _rendera_pdf(
                zip_bytes, '1_Situationsplan', 'pres_situationsplan.png')
            _rendera_pdf(
                zip_bytes, '3_Fasadritning', 'pres_fasadritning.png')
        finally:
            ctx.close()
            br.close()


def kor_iphone():
    with sync_playwright() as pw:
        br, ctx, page = _starta(pw, {'width': 390, 'height': 844}, scale=1)
        try:
            _till_steg1_efter_sok(page)
            _till_steg2_contura_forsta(page)
            _till_steg3_centrerad(page, 'nej')
            _skarm(page, os.path.join(UT, 'pres_steg3_iphone.png'))
        finally:
            ctx.close()
            br.close()


def main():
    os.makedirs(UT, exist_ok=True)
    kor_dator()
    kor_iphone()


if __name__ == '__main__':
    main()
