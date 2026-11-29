'''Session 387: bilder EFTER av steg 2 for Contura 510 Style, Jotul F 305 LL,
Contura i51, samt varumarkesknapparna (utan Schiedel).
Dator 1440x900 scale 2 + iPhone 390x844. Mot localhost:8000 KUNDFLODE=1.'''
import json
import os
import time

from playwright.sync_api import sync_playwright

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
    ctx = br.new_context(viewport=viewport, device_scale_factor=scale)
    page = ctx.new_page()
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
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    time.sleep(0.4)


def _valj_modell(page, varumarke, modell_sok):
    page.evaluate('''(vm) => {
        var cards = document.querySelectorAll('#eld-brand-grid .brand-card');
        for (var i = 0; i < cards.length; i++) {
            if (cards[i].textContent.trim().indexOf(vm) !== -1) {
                cards[i].click();
                return;
            }
        }
    }''', varumarke)
    page.wait_for_selector(
        '#eld-mod-sel optgroup', state='attached', timeout=20000)
    time.sleep(0.5)
    page.evaluate('''(mod) => {
        var sel = document.getElementById('eld-mod-sel');
        for (var i = 0; i < sel.options.length; i++) {
            var txt = sel.options[i].text || '';
            if (txt.indexOf(mod) !== -1) {
                sel.value = sel.options[i].value;
                sel.dispatchEvent(new Event('change'));
                return txt;
            }
        }
        return null;
    }''', modell_sok)
    time.sleep(0.4)


def _till_steg2(page, varumarke, modell_sok):
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', timeout=60000)
    time.sleep(0.8)
    page.wait_for_selector('#eld-brand-grid .brand-card', timeout=20000)
    time.sleep(0.4)
    _valj_modell(page, varumarke, modell_sok)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.3)


def _infonotis(page):
    return page.evaluate('''() => {
        var w = document.getElementById('eld-rokror-wrap');
        var wrap_visible = !!(w && w.style.display !== 'none');
        var box = document.getElementById('eld-matt-ruta');
        var box_text = box ? box.textContent : '';
        var inp = document.getElementById('eld-rokror-diam');
        var seg = document.getElementById('eld-rokror-seg');
        var seg_val = null;
        if (seg) {
            var act = seg.querySelector('.seg-btn.active');
            seg_val = act ? act.dataset.value : null;
        }
        var modSel = document.getElementById('eld-mod-sel');
        var modTxt = '';
        if (modSel && modSel.selectedIndex >= 0) {
            modTxt = modSel.options[modSel.selectedIndex].text;
        }
        return {
            modell_text: modTxt,
            rokror_wrap_visible: wrap_visible,
            faktaruta_text: box_text,
            diam_value: inp ? inp.value : null,
            seg_val: seg_val
        };
    }''')


def _varumarken(page):
    return page.evaluate('''() => {
        var cards = document.querySelectorAll('#eld-brand-grid .brand-card');
        var out = [];
        cards.forEach(function(c) { out.push(c.textContent.trim()); });
        return out;
    }''')


def _skarm(page, path):
    _los_header(page)
    page.screenshot(path=path, full_page=True)
    print('OK ' + os.path.basename(path))


def kor(viewport, scale, suffix):
    with sync_playwright() as pw:
        br, ctx, page = _starta(pw, viewport, scale=scale)
        try:
            print('=== %s ===' % suffix)
            _till_steg1_efter_sok(page)

            _till_steg2(page, 'Contura', '510 Style')
            info = _infonotis(page)
            print('510 Style', suffix, info)
            _skarm(page, os.path.join(UT, 'efter_%s_contura510.png' % suffix))

            _valj_modell(page, 'Contura', 'i51')
            info = _infonotis(page)
            print('i51', suffix, info)
            _skarm(page, os.path.join(UT, 'efter_%s_contura_i51.png' % suffix))

            _valj_modell(page, 'J\u00f8tul', 'F 305 LL')
            info = _infonotis(page)
            print('F305LL', suffix, info)
            _skarm(page, os.path.join(UT, 'efter_%s_jotul_f305.png' % suffix))

            print('Varumarken:', _varumarken(page))
            page.evaluate(
                '() => document.getElementById(\"eld-brand-grid\")'
                '.scrollIntoView()')
            time.sleep(0.2)
            _skarm(page,
                   os.path.join(UT, 'efter_%s_varumarken.png' % suffix))
        finally:
            ctx.close()
            br.close()


if __name__ == '__main__':
    kor({'width': 1440, 'height': 900}, 2, 'dator')
    kor({'width': 390, 'height': 844}, 1, 'iphone')
