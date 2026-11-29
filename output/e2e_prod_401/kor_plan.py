'''Genererar plan_ov.zip + plan_ov.png via UI-flode med overvaning Sovrum.'''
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


def _vanta(page, sel, timeout=15000):
    page.wait_for_selector(sel, state='attached', timeout=timeout)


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
            if (sel.options[i].text.trim() === '510 Style' && sel.options[i].value !== '') {
                sel.value = sel.options[i].value;
                sel.dispatchEvent(new Event('change'));
                break;
            }
        }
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
    diag_s2 = page.evaluate('''() => ({
        eldData: !!eldData,
        byggnader_n: eldData && eldData.byggnader ? eldData.byggnader.length : 0,
        on_property_n: eldData && eldData.byggnader ? eldData.byggnader.filter(function(b){return b.on_property;}).length : 0,
        validera: typeof eldValideraSteg2 === 'function' ? eldValideraSteg2() : null
    })''')
    print('diag efter steg2:', diag_s2)
    page.evaluate('eldGoToPlacering()')
    page.wait_for_function(
        "() => { var p = document.getElementById('eldp3'); return !!(p && p.classList.contains('active')); }",
        timeout=20000)
    time.sleep(1.4)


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
    diag_fore = page.evaluate('''() => ({
        kundflode: typeof _KUNDFLODE !== 'undefined' ? _KUNDFLODE : null,
        kommunkrav: typeof ELD_KOMMUNKRAV !== 'undefined' ? ELD_KOMMUNKRAV : null,
        placement: typeof eldPlacement !== 'undefined' ? eldPlacement : null,
        local_coords_len: typeof eldLocalCoords !== 'undefined' && eldLocalCoords ? eldLocalCoords.length : 0,
        zoner_svar: typeof eldZonerSvar !== 'undefined' ? eldZonerSvar : null,
        rokkanal_checked: (document.querySelector('[name=rokkanal]:checked') || {}).value || null,
        fasad_aktiv: typeof eldFasadStegAktivt === 'function' ? eldFasadStegAktivt() : null,
        eldp4f: !!document.getElementById('eldp4f'),
        eldp4: !!document.getElementById('eldp4'),
        err_text: (document.getElementById('eld-err') || {}).textContent || null,
        err_hidden: (document.getElementById('eld-err') || {className: ''}).className
    })''')
    with open(os.path.join(UT, 'plan_diag_fore.txt'), 'w', encoding='utf-8') as f:
        import json as _j
        f.write(_j.dumps(diag_fore, ensure_ascii=False, indent=2))
    page.evaluate('eldStep3Next()')
    time.sleep(1.0)
    diag_efter = page.evaluate('''() => ({
        eldp4f_active: !!(document.getElementById('eldp4f') && document.getElementById('eldp4f').classList.contains('active')),
        eldp4_active: !!(document.getElementById('eldp4') && document.getElementById('eldp4').classList.contains('active')),
        doc_items: document.querySelectorAll('.doc-item').length,
        err_text: (document.getElementById('eld-err') || {}).textContent || null,
        err_hidden: (document.getElementById('eld-err') || {className: ''}).className,
        current_step: (function(){var l = document.querySelectorAll('[id^=eldp]');var out = [];for (var i = 0; i < l.length; i++) { if (l[i].classList.contains('active')) out.push(l[i].id);} return out;})()
    })''')
    with open(os.path.join(UT, 'plan_diag_efter.txt'), 'w', encoding='utf-8') as f:
        import json as _j
        f.write(_j.dumps(diag_efter, ensure_ascii=False, indent=2))
    page.wait_for_function(
        '''() => {
            var f = document.getElementById('eldp4f');
            var r = document.querySelector('.doc-item');
            if (f && f.classList.contains('active')) return 'fasad';
            if (r) return 'resultat';
            return false;
        }''', timeout=60000)
    fasad_syns = page.evaluate(
        '(function(){var f=document.getElementById("eldp4f");'
        'return !!(f && f.classList.contains("active"));})()'
    )
    print('fasad_syns:', fasad_syns)
    if not fasad_syns:
        raise RuntimeError('Fasadsteget visas inte - gick till resultat direkt')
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


def _rendera(zip_path, mal_png):
    import pymupdf
    z = zipfile.ZipFile(zip_path)
    namn = [n for n in z.namelist() if 'Planritning' in n and n.endswith('.pdf')]
    if not namn:
        raise RuntimeError('ingen Planritning i zip: ' + zip_path)
    tmp_pdf = mal_png.replace('.png', '.pdf')
    with open(tmp_pdf, 'wb') as f:
        f.write(z.read(namn[0]))
    doc = pymupdf.open(tmp_pdf)
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(mal_png)
    sidor = []
    for p in range(len(doc)):
        sidor.append(doc[p].get_text())
    doc.close()
    return sidor


if __name__ == '__main__':
    mal_zip = os.path.join(UT, 'plan_ov.zip')
    mal_png = os.path.join(UT, 'plan_ov.png')
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(viewport={'width': 1440, 'height': 900},
                              device_scale_factor=2)
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=15000)
        _steg1_taby(page)
        _steg2(page)
        _placera_center(page)
        _generera_zip(page, mal_zip)
        ctx.close()
        br.close()
    sidor = _rendera(mal_zip, mal_png)
    with open(os.path.join(UT, 'plan_ov_text.txt'), 'w', encoding='utf-8') as f:
        for i, s in enumerate(sidor):
            f.write('=== sida ' + str(i + 1) + ' ===\n' + s + '\n')
    print('PLAN OK:', mal_png, 'sidor:', len(sidor))
