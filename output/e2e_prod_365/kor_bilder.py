'''Bilder for session 365: iPhone 390x844 bilder av steg 1 karta, steg 3 omrade/ja/dra,
samt planritning_0160.png renderad fran 0160-zippen.
Playwright mot https://startklart.ai, kod inmatad via /api/pilot/kod. Chrome kanalen chrome,
args --no-proxy-server, wait_until domcontentloaded. TLS-verifiering ror vi aldrig.
'''
import json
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


def _vanta_steg(page, sel, timeout=15000):
    page.wait_for_selector(sel, state='attached', timeout=timeout)


def _valj_kommun(page, namn, prefix='eld'):
    page.select_option('#' + prefix + '-kommun', namn)
    time.sleep(1.4)


def _skriv(page, sel, varde):
    page.fill(sel, '')
    page.type(sel, varde, delay=35)


def _oppna_eldstad(page):
    page.evaluate('startEldstad()')


def _losa_header(page):
    page.evaluate('''() => {
        document.querySelectorAll('.hdr, header').forEach(h => {
            if (getComputedStyle(h).position === 'fixed'
                || getComputedStyle(h).position === 'sticky') {
                h.style.position = 'static';
            }
        });
    }''')


def _steg1_taby_lahall(page, nummer):
    _oppna_eldstad(page)
    _vanta_steg(page, '#eldp1')
    _valj_kommun(page, 'T\u00e4by', 'eld')
    _skriv(page, '#eld-trakt', 'Lah\u00e4ll')
    _skriv(page, '#eld-nummer', nummer)
    time.sleep(0.5)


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


def _ladda_till_steg2(page):
    _oppna_eldstad(page)
    _vanta_steg(page, '#eldp1')
    _valj_kommun(page, 'T\u00e4by', 'eld')
    _skriv(page, '#eld-trakt', 'Lah\u00e4ll')
    _skriv(page, '#eld-nummer', '12,9')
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
                har_byggnader: !!(window.eldMapLayers && eldMapLayers.bldgs && eldMapLayers.bldgs.length)
            };
        })()''')
        with open(os.path.join(UT, 'steg1_karta_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(info))

        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _ladda_till_steg2(page)
        _steg2_till_steg3(page)
        _placera_eldstad_center(page)
        _losa_header(page)
        page.evaluate('document.getElementById("eldp3").scrollIntoView();')
        time.sleep(0.3)
        page.screenshot(path=os.path.join(UT, 'steg3_omrade_iphone.png'),
                        full_page=True)
        omrade = page.evaluate('''(function(){
            var ruta = document.querySelector('[data-zon="innervagg"]');
            var pil_lab = Array.prototype.map.call(
                document.querySelectorAll('.eld-pil-label'),
                function(e){return e.textContent.trim();});
            return {fraga: ruta ? ruta.textContent : '', pilar: pil_lab};
        })()''')
        with open(os.path.join(UT, 'steg3_omrade_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(omrade, ensure_ascii=False))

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
        page.evaluate('_eldZoomVid(eldPlacement.x, eldPlacement.y)')
        page.evaluate('eldDrawCanvas()')
        time.sleep(0.6)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg3_ja_iphone.png'),
                        full_page=True)
        info_ja = page.evaluate('''(function(){
            var innerv_labels = Array.prototype.map.call(
                document.querySelectorAll('.eld-innerv-label'),
                function(e){return {text: e.textContent.trim(), hidden: e.style.display==='none'};});
            var ruta = document.querySelector('[data-zon="innervagg"]');
            var text = ruta ? ruta.textContent : '';
            return {innerv_labels: innerv_labels, ruta: text};
        })()''')
        with open(os.path.join(UT, 'steg3_ja_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(info_ja, ensure_ascii=False))

        page.evaluate('''(function(){
            if (typeof _eldZoomUt === 'function') _eldZoomUt();
            else {
                var b = document.getElementById('eld-zoom-ut');
                if (b) b.click();
            }
        })()''')
        time.sleep(0.4)
        page.evaluate('''(function(){
            if (!window.eldInnerCoords) return;
            var ic = eldInnerCoords; if (!ic || ic.length < 3) return;
            var minX = Infinity, pt = null;
            for (var i = 0; i < ic.length; i++) {
                if (ic[i][0] < minX) { minX = ic[i][0]; pt = ic[i]; }
            }
            if (!pt) return;
            var tgt_x = pt[0];
            var tgt_y = pt[1];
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
        time.sleep(0.6)
        _losa_header(page)
        page.screenshot(path=os.path.join(UT, 'steg3_dra_iphone.png'),
                        full_page=True)
        dra_info = page.evaluate('''(function(){
            var rg = eldRiktningGrad !== null ? eldRiktningGrad
                      : eldAutoRiktning(eldPlacement.x, eldPlacement.y);
            var av4 = eldFyraAvstand(eldPlacement.x, eldPlacement.y, rg);
            var pil = Array.prototype.map.call(
                document.querySelectorAll('.eld-pil-label'),
                function(e){return e.textContent.trim();});
            var kand_div = document.querySelector('[data-zon="kand"]');
            return {av4: av4, pil: pil, kand: kand_div ? kand_div.textContent.trim() : ''};
        })()''')
        with open(os.path.join(UT, 'steg3_dra_info.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(json.dumps(dra_info, ensure_ascii=False))

        ctx.close()
        br.close()


def _rita_planritning():
    import pymupdf
    import zipfile
    zip_sok = os.path.join(HAR, '0160', 'paket.zip')
    if not os.path.isfile(zip_sok):
        print('ZIP SAKNAS:', zip_sok)
        return
    z = zipfile.ZipFile(zip_sok)
    namn = [n for n in z.namelist() if n.endswith('_Planritning.pdf')]
    if not namn:
        print('ingen planritning i zip')
        return
    out_pdf = os.path.join(UT, 'planritning_0160.pdf')
    with open(out_pdf, 'wb') as f:
        f.write(z.read(namn[0]))
    doc = pymupdf.open(out_pdf)
    sida = doc[0]
    pix = sida.get_pixmap(dpi=200)
    pix.save(os.path.join(UT, 'planritning_0160.png'))
    text_info = {}
    text_info['antal_sidor'] = doc.page_count
    text_info['har_meter_skala'] = any('meter (skala' in sida.get_text() for sida in doc)
    text_info['har_innervagg_rad'] = any('Innerv' in sida.get_text() for sida in doc)
    doc.close()
    with open(os.path.join(UT, 'planritning_0160_info.txt'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(text_info, ensure_ascii=False))


if __name__ == '__main__':
    _kor_iphone()
    _rita_planritning()
    print('BILDER OK:', UT)
