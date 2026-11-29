'''Presentationsbilder for 2026-11-05. Dator 1440x900 (dsf 2) + iPhone 390x844.
Fem UI-vyer: steg1 karta, steg2 fasad, steg3 placering, handlingar.
Samt pres_planritning.png och pres_fasadritning.png (200 dpi ur 0160-zip).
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
UT = os.path.join(HAR, 'presentation')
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


def _steg1(page, nummer='12,9'):
    page.evaluate('startEldstad()')
    _vanta_steg(page, '#eldp1')
    page.select_option('#eld-kommun', 'T\u00e4by')
    time.sleep(1.4)
    page.fill('#eld-trakt', 'Lah\u00e4ll')
    page.fill('#eld-nummer', nummer)
    time.sleep(0.5)


def _sok_och_valj_byggnad(page):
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
    time.sleep(0.8)


def _till_steg2(page):
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    _vanta_steg(page, '#eldp2.active', timeout=60000)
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


def _till_steg3(page):
    page.evaluate('eldGoToPlacering()')
    _vanta_steg(page, '#eldp3', timeout=20000)
    time.sleep(1.4)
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
    time.sleep(0.6)
    page.evaluate('''(function(){
        var b = document.querySelector('[data-ifinns="nej"]');
        if (b) b.click();
    })()''')
    time.sleep(0.5)


def _till_steg4_fasad(page):
    page.evaluate('eldStep3Next()')
    _vanta_steg(page, '#eldp4f.active', timeout=60000)
    page.wait_for_function(
        "() => { var img = document.getElementById('eld-fv-img'); return img && img.complete && img.naturalWidth > 0; }",
        timeout=60000)
    time.sleep(1.2)


def _till_handlingar(page):
    page.wait_for_selector('#eld-takform-grid', state='attached', timeout=15000)
    page.evaluate('''(function(){
        var tb = document.querySelector('#eld-takform-grid [data-value="sadeltak"]');
        if (tb) tb.click();
    })()''')
    time.sleep(0.5)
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
    time.sleep(2)


def _kor_vy(view_cfg, suffix):
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**view_cfg)
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _steg1(page)
        _sok_och_valj_byggnad(page)
        _losa_header(page)
        page.evaluate('''(function(){
            var m = document.getElementById('eld-map');
            if (m) m.scrollIntoView({block: 'center'});
        })()''')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'pres_steg1_karta' + suffix + '.png'),
                        full_page=False)
        _till_steg2(page)
        _till_steg3(page)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp3").scrollIntoView();')
        time.sleep(0.3)
        page.screenshot(path=os.path.join(UT, 'pres_steg3_placering' + suffix + '.png'),
                        full_page=False)
        _till_steg4_fasad(page)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp4f").scrollIntoView();')
        time.sleep(0.3)
        page.screenshot(path=os.path.join(UT, 'pres_steg2_fasad' + suffix + '.png'),
                        full_page=False)
        _till_handlingar(page)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp4").scrollIntoView();')
        time.sleep(0.5)
        page.screenshot(path=os.path.join(UT, 'pres_handlingar' + suffix + '.png'),
                        full_page=False)
        ctx.close()
        br.close()


def _rita_pdfs():
    import pymupdf
    zp = os.path.join(HAR, '0160_innerv', 'paket.zip')
    if not os.path.isfile(zp):
        print('ZIP SAKNAS:', zp)
        return
    z = zipfile.ZipFile(zp)
    for sok, out in [('Planritning', 'pres_planritning'),
                     ('Fasadritning', 'pres_fasadritning')]:
        namn = [n for n in z.namelist() if sok in n]
        if not namn:
            print('saknar', sok)
            continue
        pdf_tmp = os.path.join(UT, out + '.pdf')
        with open(pdf_tmp, 'wb') as f:
            f.write(z.read(namn[0]))
        doc = pymupdf.open(pdf_tmp)
        pix = doc[0].get_pixmap(dpi=200)
        pix.save(os.path.join(UT, out + '.png'))
        doc.close()
        os.remove(pdf_tmp)


if __name__ == '__main__':
    _kor_vy(_dator(), '')
    _kor_vy(_iphone(), '_iphone')
    _rita_pdfs()
    print('PRES OK:', UT)
