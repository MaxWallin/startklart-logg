'''Bilder for session 366 kartlaggning: steg 3 pa dator (1440x900 dsf 2 + 1280x900 dsf 1)
och iPhone 390x844 mot LOKAL server http://localhost:8000, KUNDFLODE=1.
Hamtar matt pa canvas och overlay for att verifiera orsaken till misalignment.
'''
import json
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright

BAS = 'http://localhost:8000'
UT = HAR


def _iphone():
    return {'viewport': {'width': 390, 'height': 844},
            'device_scale_factor': 3,
            'is_mobile': True,
            'has_touch': True,
            'user_agent': ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like '
                           'Mac OS X) AppleWebKit/605.1.15 (KHTML, like '
                           'Gecko) Version/17.0 Mobile/15E148 Safari/604.1')}


def _dator(w, h, dsf):
    return {'viewport': {'width': w, 'height': h},
            'device_scale_factor': dsf,
            'is_mobile': False,
            'has_touch': False}


def _losa_header(page):
    page.evaluate('''() => {
        document.querySelectorAll('.hdr, header').forEach(h => {
            if (getComputedStyle(h).position === 'fixed'
                || getComputedStyle(h).position === 'sticky') {
                h.style.position = 'static';
            }
        });
    }''')


def _ladda_steg3(page):
    page.goto(BAS, wait_until='domcontentloaded')
    page.wait_for_load_state('networkidle', timeout=15000)
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', state='attached', timeout=15000)
    page.select_option('#eld-kommun', 'T\u00e4by')
    time.sleep(1.0)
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
    time.sleep(0.4)
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', state='attached', timeout=60000)
    time.sleep(2)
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
    page.wait_for_selector('#eldp3', state='attached', timeout=20000)
    time.sleep(1.2)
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


def _info_canvas_overlay(page):
    return page.evaluate('''(function(){
        var cv = document.getElementById('eld-canvas');
        var ov = document.getElementById('eld-overlay');
        var wrap = document.querySelector('.floorplan-wrap');
        function br(el){
            var r = el ? el.getBoundingClientRect() : null;
            return r ? {w: r.width, h: r.height, l: r.left, t: r.top} : null;
        }
        var mobil = window.matchMedia && window.matchMedia('(max-width: 767.98px)').matches;
        var flam = document.querySelector('.eld-eldbl');
        var pil = document.querySelectorAll('.eld-pil-label');
        var zbl = document.querySelector('.eld-zbl');
        return {
            cv_native: cv ? {w: cv.width, h: cv.height} : null,
            cv_rect: br(cv),
            ov_rect: br(ov),
            wrap_rect: br(wrap),
            vw: window.innerWidth,
            dpr: window.devicePixelRatio,
            mobil: !!mobil,
            kundflode: window._KUNDFLODE,
            flam_rect: br(flam),
            flam_style: flam ? {left: flam.style.left, top: flam.style.top} : null,
            pil_count: pil.length,
            pil_styles: Array.prototype.map.call(pil, function(p){return {left: p.style.left, top: p.style.top, text: p.textContent};}),
            zbl_rect: br(zbl),
            zbl_style: zbl ? {left: zbl.style.left, top: zbl.style.top} : null,
            scale: window.eldScale,
            offX: window.eldOffX,
            offY: window.eldOffY,
        };
    })()''')


def _kor_variant(pw, namn, ctx_params):
    br = pw.chromium.launch(headless=True, channel='chrome',
                            args=['--no-proxy-server'])
    ctx = br.new_context(**ctx_params)
    page = ctx.new_page()
    _ladda_steg3(page)
    _losa_header(page)
    page.evaluate('document.getElementById("eldp3").scrollIntoView();')
    time.sleep(0.4)
    page.screenshot(path=os.path.join(UT, 'steg3_' + namn + '.png'),
                    full_page=True)
    info = _info_canvas_overlay(page)
    with open(os.path.join(UT, 'steg3_' + namn + '_info.txt'), 'w',
              encoding='utf-8') as f:
        f.write(json.dumps(info, ensure_ascii=False, indent=2))
    br.close()


def main():
    with sync_playwright() as pw:
        _kor_variant(pw, 'dator_1440_dsf2', _dator(1440, 900, 2))
        _kor_variant(pw, 'dator_1280_dsf1', _dator(1280, 900, 1))
        _kor_variant(pw, 'iphone', _iphone())


if __name__ == '__main__':
    main()
