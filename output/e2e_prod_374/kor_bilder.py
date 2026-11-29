'''Bilder for session 374: steg3 pa dator (1440x900 dsf 2) och iPhone (390x844),
samt plan_horn.png ur UI-flode och plan_fv.png ur 0160-zippen.

Alla korningar: Chrome kanalen chrome, args=['--no-proxy-server'],
wait_until='domcontentloaded'. TLS verifieras alltid.
'''
import json
import os
import sys
import time
import zipfile

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
from pw_prod import satt_pilotcookie

BAS = 'https://startklart.ai'
UT = os.path.join(HAR, 'extra')
os.makedirs(UT, exist_ok=True)


def _dator():
    return {'viewport': {'width': 1440, 'height': 900},
            'device_scale_factor': 2}


def _iphone():
    return {'viewport': {'width': 390, 'height': 844},
            'device_scale_factor': 3,
            'is_mobile': True,
            'has_touch': True,
            'user_agent': ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like '
                           'Mac OS X) AppleWebKit/605.1.15 (KHTML, like '
                           'Gecko) Version/17.0 Mobile/15E148 Safari/604.1')}


def _vanta_steg(page, sel, timeout=15000):
    page.wait_for_selector(sel, state='attached', timeout=timeout)


def _losa_header(page):
    page.evaluate('''() => {
        document.querySelectorAll('.hdr, header').forEach(h => {
            if (getComputedStyle(h).position === 'fixed'
                || getComputedStyle(h).position === 'sticky') {
                h.style.position = 'static';
            }
        });
    }''')


def _steg1(page):
    page.evaluate('startEldstad()')
    _vanta_steg(page, '#eldp1')
    page.select_option('#eld-kommun', 'T\u00e4by')
    time.sleep(1.4)
    page.fill('#eld-trakt', 'Lah\u00e4ll')
    page.fill('#eld-nummer', '12,9')
    time.sleep(0.5)
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
        timeout=60000)
    time.sleep(2)
    page.evaluate('''(function(){
        var onProp = (eldData.byggnader || [])
            .map(function(b, i) { return {b: b, i: i}; })
            .filter(function(x) { return x.b.on_property; });
        onProp.sort(function(a, b) { return (b.b.area_kvm || 0) - (a.b.area_kvm || 0); });
        if (onProp.length === 0) return;
        var layers = eldMapLayers || {bldgs: []};
        var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
        _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
    })()''')
    time.sleep(0.6)
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    _vanta_steg(page, '#eldp2.active', timeout=60000)
    time.sleep(2)


def _steg2(page):
    page.wait_for_selector('#eld-brand-grid .brand-card', timeout=20000)
    time.sleep(0.6)
    page.evaluate('''
        var cards = document.querySelectorAll('#eld-brand-grid .brand-card');
        for (var i = 0; i < cards.length; i++) {
            if (cards[i].textContent.trim().indexOf('Contura') !== -1) {
                cards[i].click(); break;
            }
        }
    ''')
    page.wait_for_selector('#eld-mod-sel optgroup', state='attached', timeout=20000)
    time.sleep(1.0)
    page.evaluate('''
        var sel = document.getElementById('eld-mod-sel');
        for (var i = 0; i < sel.options.length; i++) {
            if (sel.options[i].text.trim() === 'i8' && sel.options[i].value !== '') {
                sel.value = sel.options[i].value;
                sel.dispatchEvent(new Event('change')); break;
            }
        }
    ''')
    time.sleep(0.6)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.4)
    page.fill('#eld-montor-firma', 'E2E AB')
    page.evaluate('''(function(){
        var el = document.getElementById('eld-barande-konstruktion');
        if (el) { el.value = 'betongplatta'; el.dispatchEvent(new Event('change')); }
        var fl = document.getElementById('eld-forbranningsluft');
        if (fl) { fl.value = 'rumsluft'; fl.dispatchEvent(new Event('change')); }
    })()''')
    time.sleep(0.3)
    page.evaluate('eldGoToPlacering()')
    _vanta_steg(page, '#eldp3', timeout=20000)
    time.sleep(1.4)


def _placera_center(page):
    page.evaluate('''(function(){
        var ic = window.eldInnerCoords;
        if (!ic || ic.length < 3) return false;
        var sx = 0, sy = 0, n = ic.length;
        for (var i = 0; i < n; i++) { sx += ic[i][0]; sy += ic[i][1]; }
        var cx = sx/n, cy = sy/n;
        if (typeof eldPtInInner === 'function' && !eldPtInInner(cx, cy)) {
            if (typeof eldSnapTillInre === 'function') {
                var s = eldSnapTillInre(cx, cy); cx = s[0]; cy = s[1];
            }
        }
        eldPlacement = {x: cx, y: cy};
        if (typeof eldRiktningManual !== 'undefined') eldRiktningManual = false;
        if (typeof eldRiktningGrad !== 'undefined') eldRiktningGrad = null;
        if (typeof eldZonerSvar !== 'undefined') eldZonerSvar = {};
        if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
        var gb = document.getElementById('eld-btn-gen');
        if (gb) gb.disabled = false;
        if (typeof eldZonerRender === 'function') eldZonerRender();
        if (typeof _eldUppdateraNaraVagg === 'function') _eldUppdateraNaraVagg();
        return true;
    })()''')
    time.sleep(0.8)


def _dra_till_horn(page):
    page.evaluate('''(function(){
        if (!window.eldInnerCoords) return;
        var ic = eldInnerCoords; if (!ic || ic.length < 3) return;
        var minX = Infinity, maxY = -Infinity;
        for (var i = 0; i < ic.length; i++) {
            if (ic[i][0] < minX) minX = ic[i][0];
            if (ic[i][1] > maxY) maxY = ic[i][1];
        }
        var tgt_x = minX;
        var tgt_y = maxY;
        if (typeof _eldSnapRektTillInre === 'function') {
            var rg = (typeof eldAutoRiktning === 'function')
                ? eldAutoRiktning(tgt_x, tgt_y) : 0;
            var s = _eldSnapRektTillInre(tgt_x, tgt_y, rg);
            tgt_x = s[0]; tgt_y = s[1];
        }
        eldPlacement = {x: tgt_x, y: tgt_y};
        if (typeof eldRiktningManual !== 'undefined') eldRiktningManual = false;
        if (typeof eldRiktningGrad !== 'undefined') eldRiktningGrad = null;
        if (typeof eldZonerSvar !== 'undefined') eldZonerSvar = {};
        if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
        if (typeof eldZonerRender === 'function') eldZonerRender();
        if (typeof _eldUppdateraNaraVagg === 'function') _eldUppdateraNaraVagg();
    })()''')
    time.sleep(0.8)


def _klick_ja_framfor_vanster(page, med_vanster=True):
    page.evaluate('''(function(){
        var b = document.querySelector('[data-ifinns="ja"]');
        if (b) b.click();
    })()''')
    time.sleep(0.5)
    page.evaluate('''(function(sides){
        sides.forEach(function(s) {
            var b = document.querySelector('[data-isida="' + s + '"]');
            if (b) b.click();
        });
    })(%s)''' % json.dumps(['framfor', 'vanster'] if med_vanster else ['framfor']))
    time.sleep(0.4)
    page.evaluate('''(function(){
        var b = document.querySelector('[data-ibran="ja"]');
        if (b) b.click();
    })()''')
    time.sleep(0.6)


def _klick_nej(page):
    page.evaluate('''(function(){
        var b = document.querySelector('[data-ifinns="nej"]');
        if (b) b.click();
    })()''')
    time.sleep(0.5)


def _info_steg3(page):
    return page.evaluate('''(function(){
        var cv = document.getElementById('eld-canvas');
        var ov = document.getElementById('eld-overlay');
        var fl = document.querySelector('.eld-eldbl');
        var pil = Array.prototype.map.call(
            document.querySelectorAll('.eld-pil-label'),
            function(e){return e.textContent.trim();});
        var innerv = Array.prototype.map.call(
            document.querySelectorAll('.eld-innerv-label'),
            function(e){return e.textContent.trim();});
        var fl_rect = fl ? fl.getBoundingClientRect() : null;
        var cv_rect = cv ? cv.getBoundingClientRect() : null;
        var ex_canvas = null;
        if (window.eldPlacement && typeof eldToCanvas === 'function') {
            ex_canvas = eldToCanvas(eldPlacement.x, eldPlacement.y);
        }
        var naravagg = '';
        var kand = document.querySelector('[data-zon="kand"]');
        if (kand) naravagg = kand.textContent.trim();
        return {
            pil: pil,
            innerv: innerv,
            placement: window.eldPlacement || null,
            ex_canvas_px: ex_canvas,
            cv_rect: cv_rect ? {x: cv_rect.x, y: cv_rect.y,
                                 w: cv_rect.width, h: cv_rect.height,
                                 cvW: cv.width, cvH: cv.height} : null,
            fl_rect: fl_rect ? {x: fl_rect.x, y: fl_rect.y,
                                 w: fl_rect.width, h: fl_rect.height} : null,
            naravagg: naravagg
        };
    })()''')


def _mat_flamma(info):
    '''Beraknar skillnad mellan flammans mitt och eldstadens mitt i CSS px.'''
    if not info['fl_rect'] or not info['cv_rect'] or not info['ex_canvas_px']:
        return None
    cv = info['cv_rect']
    fl = info['fl_rect']
    ex = info['ex_canvas_px']
    skala_x = cv['w'] / cv['cvW']
    skala_y = cv['h'] / cv['cvH']
    eld_css_x = cv['x'] + ex[0] * skala_x
    eld_css_y = cv['y'] + ex[1] * skala_y
    fl_mid_x = fl['x'] + fl['w'] / 2.0
    fl_mid_y = fl['y'] + fl['h'] / 2.0
    return {'eld_css': [eld_css_x, eld_css_y],
            'fl_css': [fl_mid_x, fl_mid_y],
            'diff': [fl_mid_x - eld_css_x, fl_mid_y - eld_css_y]}


def _generera_zip(page, mal_pdf):
    page.evaluate('eldStep3Next()')
    _vanta_steg(page, '#eldp4f.active', timeout=60000)
    page.wait_for_function(
        "() => { var img = document.getElementById('eld-fv-img'); return img && img.complete && img.naturalWidth > 0; }",
        timeout=60000)
    time.sleep(1.0)
    page.wait_for_selector('#eld-takform-grid', state='attached', timeout=15000)
    page.evaluate('''(function(){
        var tb = document.querySelector('#eld-takform-grid [data-value="sadeltak"]');
        if (tb) tb.click();
    })()''')
    time.sleep(0.4)
    for sel, varde in [('#eld-vagghojd-m', '2,7'),
                        ('#eld-taklutning-grader', '27'),
                        ('#eld-skorsten-over-nock-m', '1,0')]:
        try:
            page.fill(sel, varde)
        except Exception:
            pass
    time.sleep(0.3)
    page.evaluate('eldFasadStegNext()')
    _vanta_steg(page, '#eldp4.active', timeout=90000)
    time.sleep(3)
    zip_url = page.evaluate('''(function(){
        var a = document.querySelector('a[href*=".zip"]');
        return a ? a.href : null;
    })()''')
    if not zip_url:
        raise RuntimeError('ingen zip-lank hittades pa resultatsidan')
    resp = page.request.get(zip_url)
    with open(mal_pdf, 'wb') as f:
        f.write(resp.body())


def _rendera_pdf(zip_path, mal_png):
    import pymupdf
    z = zipfile.ZipFile(zip_path)
    namn = [n for n in z.namelist() if 'Planritning' in n and n.endswith('.pdf')]
    if not namn:
        print('ingen Planritning i zip:', zip_path)
        return
    tmp_pdf = mal_png.replace('.png', '.pdf')
    with open(tmp_pdf, 'wb') as f:
        f.write(z.read(namn[0]))
    doc = pymupdf.open(tmp_pdf)
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(mal_png)
    txt = doc[0].get_text()
    doc.close()
    return txt


def _kor_dator():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_dator())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _steg1(page)
        _steg2(page)
        _placera_center(page)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp3").scrollIntoView();')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg3_dator_1440.png'),
                        full_page=False)
        info_center = _info_steg3(page)
        mat_center = _mat_flamma(info_center)
        with open(os.path.join(UT, 'steg3_dator_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps({'info': info_center, 'mat': mat_center},
                               ensure_ascii=False, indent=2))

        _klick_ja_framfor_vanster(page, med_vanster=True)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp3").scrollIntoView();')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg3_innervagg_dator_1440.png'),
                        full_page=False)
        info_fv = _info_steg3(page)
        with open(os.path.join(UT, 'steg3_innervagg_dator_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(info_fv, ensure_ascii=False, indent=2))

        ctx.close()
        br.close()


def _kor_iphone():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_iphone())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _steg1(page)
        _steg2(page)
        _dra_till_horn(page)
        _klick_nej(page)
        page.evaluate('_eldZoomVid(eldPlacement.x, eldPlacement.y)')
        page.evaluate('eldDrawCanvas()')
        time.sleep(0.5)
        _losa_header(page)
        page.evaluate('document.getElementById("eld-canvas").scrollIntoView({block: "center"})')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg3_horn_iphone.png'),
                        full_page=False)
        info_horn = _info_steg3(page)
        with open(os.path.join(UT, 'steg3_horn_iphone_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(info_horn, ensure_ascii=False, indent=2))

        _generera_zip(page, os.path.join(UT, 'plan_horn.zip'))

        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _steg1(page)
        _steg2(page)
        _placera_center(page)
        _klick_ja_framfor_vanster(page, med_vanster=False)
        page.evaluate('_eldZoomVid(eldPlacement.x, eldPlacement.y)')
        page.evaluate('eldDrawCanvas()')
        time.sleep(0.5)
        _losa_header(page)
        page.evaluate('document.getElementById("eld-canvas").scrollIntoView({block: "center"})')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg3_innervagg_iphone.png'),
                        full_page=False)
        info_fv_i = _info_steg3(page)
        with open(os.path.join(UT, 'steg3_innervagg_iphone_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(info_fv_i, ensure_ascii=False, indent=2))

        ctx.close()
        br.close()


def _rendera_bada():
    txt_horn = _rendera_pdf(os.path.join(UT, 'plan_horn.zip'),
                            os.path.join(UT, 'plan_horn.png'))
    txt_fv = _rendera_pdf(os.path.join(HAR, '0160', 'paket.zip'),
                          os.path.join(UT, 'plan_fv.png'))
    with open(os.path.join(UT, 'plan_text.txt'), 'w', encoding='utf-8') as f:
        f.write('HORN:\n' + (txt_horn or '') + '\n\nFV:\n' + (txt_fv or ''))


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'alla'
    if arg in ('alla', 'dator'):
        _kor_dator()
    if arg in ('alla', 'iphone'):
        _kor_iphone()
    if arg in ('alla', 'iphone', 'rendera'):
        _rendera_bada()
    print('BILDER OK:', UT)
