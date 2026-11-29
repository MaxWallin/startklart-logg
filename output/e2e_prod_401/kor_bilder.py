'''Bilder for session 401: startsida iPhone/dator, steg2 iPhone (Contura 510 Style),
steg3 rumsval dator/iPhone, plan_ov.png (planritning med overvaning Sovrum).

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


def _vanta(page, sel, timeout=15000):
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


def _bild_startsida(page, mal):
    page.goto(BAS, wait_until='domcontentloaded')
    page.wait_for_load_state('networkidle', timeout=15000)
    page.wait_for_selector('#cat-grid .cat-card', timeout=15000)
    time.sleep(1.0)
    _losa_header(page)
    page.screenshot(path=mal, full_page=True)
    labels = page.evaluate('''() => {
        return Array.from(document.querySelectorAll('#cat-grid .cat-label')).map(e => e.textContent.trim());
    }''')
    return labels


def _steg1_taby(page):
    page.evaluate('startEldstad()')
    _vanta(page, '#eldp1')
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
    page.click('#eld-antal-van .seg-btn[data-value="2"]')
    time.sleep(0.3)
    page.click('#eld-steg1-nasta')
    _vanta(page, '#eldp2.active', timeout=60000)
    time.sleep(2)


def _steg2_valj_510style(page):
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
    valt = page.evaluate('''
        (function(){
            var sel = document.getElementById('eld-mod-sel');
            for (var i = 0; i < sel.options.length; i++) {
                if (sel.options[i].text.trim() === '510 Style' && sel.options[i].value !== '') {
                    sel.value = sel.options[i].value;
                    sel.dispatchEvent(new Event('change'));
                    return sel.options[i].text;
                }
            }
            return null;
        })()
    ''')
    time.sleep(0.8)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.4)
    try:
        page.fill('#eld-montor-firma', 'E2E AB')
    except Exception:
        pass
    page.evaluate('''(function(){
        var bk = document.getElementById('eld-barande-konstruktion');
        if (bk && bk.offsetParent !== null) { bk.value = 'betongplatta'; bk.dispatchEvent(new Event('change')); }
        var fl = document.getElementById('eld-forbranningsluft');
        if (fl && fl.offsetParent !== null) { fl.value = 'rumsluft'; fl.dispatchEvent(new Event('change')); }
    })()''')
    time.sleep(0.3)
    return valt


def _info_steg2(page):
    return page.evaluate('''() => {
        var ruta = document.getElementById('eld-matt-ruta');
        var rok = document.querySelectorAll('[name="rokkanal"]');
        var kommer_snart_etiketter = Array.from(
            document.querySelectorAll('#view-eldstad .cat-soon')
        ).map(e => e.textContent.trim());
        var rokkanal_info = [];
        for (var i = 0; i < rok.length; i++) {
            var ipt = rok[i];
            rokkanal_info.push({
                value: ipt.value,
                checked: ipt.checked,
                disabled: ipt.disabled
            });
        }
        return {
            matt_ruta_text: ruta ? ruta.innerText : '',
            matt_ruta_syns: ruta ? ruta.style.display !== 'none' : false,
            rokkanal: rokkanal_info,
            kommer_snart_etiketter_i_steg2: kommer_snart_etiketter
        };
    }''')


def _placera_center(page):
    page.wait_for_function(
        '() => !!(window.eldInnerCoords && window.eldInnerCoords.length >= 3)',
        timeout=30000)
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


def _info_rum(page):
    return page.evaluate('''() => {
        var bo = document.getElementById('eld-rum-seg');
        var ov = document.getElementById('eld-rum-ov-seg');
        var bo_knappar = bo ? Array.from(bo.querySelectorAll('.seg-btn')).map(b => ({
            label: b.textContent.trim(), active: b.classList.contains('active'),
            aria_pressed: b.getAttribute('aria-pressed')
        })) : null;
        var ov_knappar = ov ? Array.from(ov.querySelectorAll('.seg-btn')).map(b => ({
            label: b.textContent.trim(), active: b.classList.contains('active'),
            aria_pressed: b.getAttribute('aria-pressed')
        })) : null;
        var hall = Array.from(document.querySelectorAll('.seg-btn')).map(b => b.textContent.trim()).filter(t => t === 'Hall');
        return {
            bottenvaning: bo_knappar,
            overvaning: ov_knappar,
            hall_knappar: hall
        };
    }''')


def _generera_zip(page, mal_zip):
    page.evaluate(
        '(a) => {'
        'if(typeof eldZonerSvar!=="undefined"){'
        'eldZonerSvar={innervagg_finns:a.f, sidor:a.s, brannbar:a.b};'
        'if(typeof eldZonerUppdateraGenKnapp==="function") eldZonerUppdateraGenKnapp();'
        'if(typeof eldZonerRender==="function") eldZonerRender();}'
        '}', {'f': 'nej', 's': [], 'b': ''}
    )
    time.sleep(0.4)
    page.evaluate('eldStep3Next()')
    _vanta(page, '#eldp4f.active', timeout=60000)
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
    _vanta(page, '#eldp4.active', timeout=90000)
    time.sleep(3)
    zip_url = page.evaluate('''(function(){
        var a = document.querySelector('a[href*=".zip"]');
        return a ? a.href : null;
    })()''')
    if not zip_url:
        raise RuntimeError('ingen zip-lank hittades pa resultatsidan')
    resp = page.request.get(zip_url)
    with open(mal_zip, 'wb') as f:
        f.write(resp.body())


def _rendera_pdf(zip_path, mal_png):
    import pymupdf
    z = zipfile.ZipFile(zip_path)
    namn = [n for n in z.namelist() if 'Planritning' in n and n.endswith('.pdf')]
    if not namn:
        print('ingen Planritning i zip:', zip_path)
        return None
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

        labels = _bild_startsida(page, os.path.join(UT, 'startsida_dator_1440.png'))
        with open(os.path.join(UT, 'startsida_dator_labels.txt'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(labels, ensure_ascii=False, indent=2))

        _steg1_taby(page)
        valt = _steg2_valj_510style(page)
        info2 = _info_steg2(page)
        with open(os.path.join(UT, 'steg2_dator_info.txt'), 'w', encoding='utf-8') as f:
            f.write('vald_modell: ' + str(valt) + '\n')
            f.write(json.dumps(info2, ensure_ascii=False, indent=2))
        page.evaluate('eldGoToPlacering()')
        page.wait_for_function(
            "() => { var p = document.getElementById('eldp3'); return !!(p && p.classList.contains('active')); }",
            timeout=20000)
        time.sleep(1.4)
        _placera_center(page)
        time.sleep(0.4)
        info_rum = _info_rum(page)
        with open(os.path.join(UT, 'steg3_rum_dator_info.txt'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(info_rum, ensure_ascii=False, indent=2))
        _losa_header(page)
        page.evaluate('''() => {
            var ov = document.getElementById('eld-rum-ov-seg');
            if (ov) ov.scrollIntoView({block: 'center'});
        }''')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg3_rum_dator_1440.png'), full_page=False)

        _generera_zip(page, os.path.join(UT, 'plan_ov.zip'))

        ctx.close()
        br.close()


def _kor_iphone():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_iphone())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)

        labels = _bild_startsida(page, os.path.join(UT, 'startsida_iphone.png'))
        with open(os.path.join(UT, 'startsida_iphone_labels.txt'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(labels, ensure_ascii=False, indent=2))

        _steg1_taby(page)
        valt = _steg2_valj_510style(page)
        info2 = _info_steg2(page)
        with open(os.path.join(UT, 'steg2_iphone_info.txt'), 'w', encoding='utf-8') as f:
            f.write('vald_modell: ' + str(valt) + '\n')
            f.write(json.dumps(info2, ensure_ascii=False, indent=2))
        _losa_header(page)
        page.evaluate('''() => {
            var ruta = document.getElementById('eld-matt-ruta');
            if (ruta) ruta.scrollIntoView({block: 'start'});
        }''')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg2_iphone.png'), full_page=True)

        forsok_klick = page.evaluate('''() => {
            var inv = document.querySelector('[name="rokkanal"][value="invandig"]');
            var fore = inv ? inv.checked : null;
            try { inv && inv.click(); } catch(e) {}
            var efter = inv ? inv.checked : null;
            var ut = document.querySelector('[name="rokkanal"][value="utanpaliggande"]');
            var fore2 = ut ? ut.checked : null;
            try { ut && ut.click(); } catch(e) {}
            var efter2 = ut ? ut.checked : null;
            var bef = document.querySelector('[name="rokkanal"][value="befintlig"]');
            return {
                invandig: {fore: fore, efter: efter, disabled: inv && inv.disabled},
                utanpaliggande: {fore: fore2, efter: efter2, disabled: ut && ut.disabled},
                befintlig_checked: bef ? bef.checked : null
            };
        }''')
        with open(os.path.join(UT, 'steg2_iphone_forsok_klick.txt'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(forsok_klick, ensure_ascii=False, indent=2))

        page.evaluate('eldGoToPlacering()')
        page.wait_for_function(
            "() => { var p = document.getElementById('eldp3'); return !!(p && p.classList.contains('active')); }",
            timeout=20000)
        time.sleep(1.4)
        _placera_center(page)
        time.sleep(0.4)
        info_rum_i = _info_rum(page)
        with open(os.path.join(UT, 'steg3_rum_iphone_info.txt'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(info_rum_i, ensure_ascii=False, indent=2))
        _losa_header(page)
        page.evaluate('''() => {
            var ov = document.getElementById('eld-rum-ov-seg');
            if (ov) ov.scrollIntoView({block: 'center'});
        }''')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg3_rum_iphone.png'), full_page=False)

        ctx.close()
        br.close()


def _rendera():
    txt = _rendera_pdf(os.path.join(UT, 'plan_ov.zip'),
                      os.path.join(UT, 'plan_ov.png'))
    with open(os.path.join(UT, 'plan_ov_text.txt'), 'w', encoding='utf-8') as f:
        f.write(txt or '')


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'alla'
    if arg in ('alla', 'dator'):
        _kor_dator()
    if arg in ('alla', 'iphone'):
        _kor_iphone()
    if arg in ('alla', 'iphone', 'rendera', 'dator'):
        _rendera()
    print('BILDER OK:', UT)
