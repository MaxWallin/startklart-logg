'''Bilder for session 360: nya steg 1 med karta, steg 2 rokkanal, steg 3 omrade/pil/zoom.
Playwright genom webbgranssnittet mot https://startklart.ai, kod inmatad via /api/pilot/kod.
Chrome: channel chrome, args --no-proxy-server, wait_until domcontentloaded.
TLS-verifiering ror vi aldrig.
'''
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
from pw_prod import satt_pilotcookie

BAS = 'https://startklart.ai'
UT = os.path.join(HAR, 'extra')
os.makedirs(UT, exist_ok=True)


def _iphone():
    return {'viewport': {'width': 390, 'height': 844},
            'device_scale_factor': 3,
            'is_mobile': True,
            'has_touch': True,
            'user_agent': ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like '
                           'Mac OS X) AppleWebKit/605.1.15 (KHTML, like '
                           'Gecko) Version/17.0 Mobile/15E148 Safari/604.1')}


def _dator():
    return {'viewport': {'width': 1280, 'height': 900}}


def _vanta_steg(page, sel, timeout=15000):
    page.wait_for_selector(sel, state='attached', timeout=timeout)


def _valj_kommun(page, namn, prefix='eld'):
    page.select_option('#' + prefix + '-kommun', namn)
    time.sleep(1.4)


def _skriv(page, sel, varde):
    page.fill(sel, '')
    page.type(sel, varde, delay=35)


def _text(page, sel):
    try:
        return page.inner_text(sel, timeout=3000).strip()
    except Exception:
        return ''


def _oppna_eldstad(page):
    page.evaluate('startEldstad()')


def _sok_och_valj_byggnad(page):
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
        timeout=60000)
    time.sleep(2)


def _valj_byggnad_och_nasta(page):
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


def _valj_contura_i8(page):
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


def _steg1_taby_lahall(page, nummer):
    _oppna_eldstad(page)
    _vanta_steg(page, '#eldp1')
    _valj_kommun(page, 'T\u00e4by', 'eld')
    _skriv(page, '#eld-trakt', 'Lah\u00e4ll')
    _skriv(page, '#eld-nummer', nummer)
    time.sleep(0.5)


def _losa_header(page):
    page.evaluate('''() => {
        document.querySelectorAll('.hdr, header').forEach(h => {
            if (getComputedStyle(h).position === 'fixed'
                || getComputedStyle(h).position === 'sticky') {
                h.style.position = 'static';
            }
        });
    }''')


def _ladda_till_steg2(page, kommun_namn='T\u00e4by', trakt='Lah\u00e4ll',
                      nummer='12,9'):
    _oppna_eldstad(page)
    _vanta_steg(page, '#eldp1')
    _valj_kommun(page, kommun_namn, 'eld')
    _skriv(page, '#eld-trakt', trakt)
    _skriv(page, '#eld-nummer', nummer)
    time.sleep(0.5)
    _sok_och_valj_byggnad(page)
    _valj_byggnad_och_nasta(page)
    _vanta_steg(page, '#eldp2.active', timeout=60000)
    time.sleep(2)
    _valj_contura_i8(page)
    time.sleep(0.6)


def _steg2_till_steg3(page):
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
    time.sleep(1.2)


def _ladda_till_steg3(page, kommun_namn='T\u00e4by', trakt='Lah\u00e4ll',
                      nummer='12,9'):
    _ladda_till_steg2(page, kommun_namn, trakt, nummer)
    _steg2_till_steg3(page)


def _placera_eldstad_center(page):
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


def _kor_iphone():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_iphone())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)

        _steg1_taby_lahall(page, '12,9')
        page.screenshot(path=os.path.join(UT, 'steg1_nummer_iphone.png'),
                        full_page=False)
        with open(os.path.join(UT, 'steg1_nummer_varde.txt'), 'w',
                  encoding='utf-8') as f:
            v = page.evaluate("document.getElementById('eld-nummer').value")
            f.write(v or '')

        _sok_och_valj_byggnad(page)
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
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg1_karta_iphone.png'),
                        full_page=True)
        info = page.evaluate('''(function(){
            return {
                selected: !!window.eldSelectedBldg,
                sub: (document.getElementById('eld-sel-sub')||{}).textContent||'',
                karta_har_byggnader: !!(window.eldMapLayers && eldMapLayers.bldgs && eldMapLayers.bldgs.length)
            };
        })()''')
        with open(os.path.join(UT, 'steg1_karta_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write('selected=%s sub=%s har_byggnader=%s\n' %
                    (info.get('selected'), info.get('sub'),
                     info.get('karta_har_byggnader')))

        page.evaluate("eldSelectedBldg = null; window.eldSelectedBldgIdx = null; var e = document.getElementById('eld-byggval-err'); if (e) { e.textContent=''; e.style.display='none'; }")
        time.sleep(0.3)
        page.click('#eld-steg1-nasta')
        time.sleep(0.6)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg1_fel_iphone.png'),
                        full_page=True)
        with open(os.path.join(UT, 'steg1_fel_text.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(_text(page, '#eld-byggval-err'))

        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _ladda_till_steg2(page)
        _losa_header(page)
        page.evaluate('''(function(){
            var inp = document.querySelector('[name="rokkanal"][value="utanpaliggande"]');
            if (inp) {
                var row = inp.closest('label');
                if (row) row.scrollIntoView({block:'center'});
            }
        })()''')
        time.sleep(0.5)
        page.screenshot(path=os.path.join(UT, 'steg2_rokkanal_iphone.png'),
                        full_page=True)
        info_rok = page.evaluate('''(function(){
            var inp = document.querySelector('[name="rokkanal"][value="utanpaliggande"]');
            if (!inp) return null;
            var row = inp.closest('label');
            var txt = row ? row.textContent.replace(/\\s+/g,' ').trim() : '';
            return {
                disabled: inp.disabled,
                class: row ? row.className : '',
                text: txt
            };
        })()''')
        with open(os.path.join(UT, 'steg2_rokkanal_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(str(info_rok))

        _steg2_till_steg3(page)
        _placera_eldstad_center(page)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp3").scrollIntoView();')
        time.sleep(0.3)
        page.screenshot(path=os.path.join(UT, 'steg3_omrade_iphone.png'),
                        full_page=True)
        info3 = page.evaluate('''(function(){
            var ruta = document.querySelector('[data-zon="innervagg"]');
            var text = ruta ? ruta.textContent : '';
            var kand = (document.querySelector('[data-zon="kand"]')||{}).textContent||'';
            return {ruta: text, kand: kand};
        })()''')
        with open(os.path.join(UT, 'steg3_omrade_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write('ruta=%s\nkand=%s\n' % (info3.get('ruta', ''),
                                              info3.get('kand', '')))

        page.evaluate('''(function(){
            var b = document.querySelector('[data-ifinns="ja"]');
            if (b) b.click();
        })()''')
        time.sleep(0.6)
        page.evaluate('''(function(){
            ['framfor', 'vanster'].forEach(function(s) {
                var b = document.querySelector('[data-isida="' + s + '"]');
                if (b) b.click();
            });
        })()''')
        time.sleep(0.4)
        page.evaluate('''(function(){
            var b = document.querySelector('[data-ibran="ja"]');
            if (b) b.click();
        })()''')
        time.sleep(0.5)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg3_ja_iphone.png'),
                        full_page=True)
        info_ja = page.evaluate('''(function(){
            var ruta = document.querySelector('[data-zon="innervagg"]');
            var text = ruta ? ruta.textContent : '';
            var mat = document.querySelector('[data-zon="ytterv"]');
            var mt = mat ? mat.textContent : '';
            return {ruta: text, mat: mt};
        })()''')
        with open(os.path.join(UT, 'steg3_ja_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write('ruta=%s\nmat=%s\n' % (info_ja.get('ruta', ''),
                                             info_ja.get('mat', '')))

        page.evaluate('''(function(){
            if (!window.eldLocalCoords) return;
            var ic = eldInnerCoords; if (!ic || ic.length < 3) return;
            var minX = Infinity, pt = null;
            for (var i = 0; i < ic.length; i++) {
                if (ic[i][0] < minX) { minX = ic[i][0]; pt = ic[i]; }
            }
            if (!pt) return;
            eldPlacement = {x: pt[0] + 0.05, y: pt[1]};
            if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
            if (typeof eldZonerRender === 'function') eldZonerRender();
            if (typeof _eldUppdateraNaraVagg === 'function') _eldUppdateraNaraVagg();
        })()''')
        time.sleep(0.5)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg3_dra_iphone.png'),
                        full_page=True)
        dra_info = page.evaluate('''(function(){
            var av = eldFyraAvstand ? eldFyraAvstand(eldPlacement.x, eldPlacement.y,
                eldRiktningGrad !== null ? eldRiktningGrad : eldAutoRiktning(eldPlacement.x, eldPlacement.y)) : {};
            return av;
        })()''')
        with open(os.path.join(UT, 'steg3_dra_info.txt'), 'w',
                  encoding='utf-8') as f:
            import json as _json
            f.write(_json.dumps(dra_info))

        page.evaluate('_eldZoomVid(eldPlacement.x, eldPlacement.y)')
        page.evaluate('eldDrawCanvas()')
        time.sleep(0.6)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg3_zooma_ut_iphone.png'),
                        full_page=True)
        with open(os.path.join(UT, 'steg3_zooma_ut_info.txt'), 'w',
                  encoding='utf-8') as f:
            zb = page.evaluate("(function(){var b=document.getElementById('eld-zoom-ut'); return b ? {hidden: b.classList.contains('hidden'), text: b.textContent.trim()} : null;})()")
            f.write(str(zb))

        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _ladda_till_steg3(page, 'Norrt\u00e4lje', 'Marum', '8,32')
        page.evaluate('eldWizStep(2)')
        time.sleep(0.6)
        _losa_header(page)
        page.evaluate('document.getElementById("eld-rokror-wrap").scrollIntoView();')
        time.sleep(0.3)
        page.screenshot(path=os.path.join(UT, 'steg2_0188_iphone.png'),
                        full_page=True)
        with open(os.path.join(UT, 'steg2_0188_info.txt'), 'w',
                  encoding='utf-8') as f:
            info_0188 = page.evaluate('''(function(){
                var w = document.getElementById('eld-rokror-wrap');
                return {display: w ? getComputedStyle(w).display : 'ingen',
                        synlig: w ? (w.offsetParent !== null) : false};
            })()''')
            f.write(str(info_0188))

        ctx.close()
        br.close()


def _kor_dator():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_dator())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _steg1_taby_lahall(page, '12,9')
        _sok_och_valj_byggnad(page)
        time.sleep(2)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg1_karta_dator.png'),
                        full_page=True)
        ctx.close()
        br.close()


if __name__ == '__main__':
    _kor_iphone()
    _kor_dator()
    print('BILDER OK:', UT)
