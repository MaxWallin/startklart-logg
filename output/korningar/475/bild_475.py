"""Session 475: bild via riktiga flodet for Taby LAHALL 12:9 + Contura i8 +
invandig, eldstaden nara vagg. Sparar steg4_invandig_dator.png i output/e2e_475/.
"""
import os
import sys

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
UT = '/Users/max/StartKlart/output/e2e_475'
os.makedirs(UT, exist_ok=True)


def _mocka(page):
    page.route('**/unpkg.com/**', lambda r: r.abort())
    page.route('**/tile.openstreetmap.org/**', lambda r: r.abort())


def _exekvera(page):
    page.goto(URL, wait_until='networkidle')
    page.evaluate("() => { startEldstad(); eldWizStep(1); }")
    page.wait_for_timeout(300)
    page.select_option('#eld-kommun', label=u'T\u00e4by')
    page.wait_for_timeout(300)
    page.fill('#eld-trakt', u'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
        timeout=20000)
    page.evaluate('''() => {
        var onProp = (eldData.byggnader || []).map(function(b, i) { return {b: b, i: i}; })
            .filter(function(x) { return x.b.on_property; });
        onProp.sort(function(a, b) { return (b.b.area_kvm || 0) - (a.b.area_kvm || 0); });
        if (onProp.length) {
            var layers = eldMapLayers || {bldgs: []};
            var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
            _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
        }
    }''')
    page.evaluate('''() => {
        var def = document.querySelector('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]');
        if (typeof eldByggValj === 'function') eldByggValj('enbostadshus', def);
    }''')
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', timeout=10000)
    page.click('#eld-atgard button[data-value="installation"]')
    page.wait_for_timeout(2500)
    page.evaluate('''() => {
        var cards = document.querySelectorAll('.brand-card');
        var k = Array.from(cards).find(function(c) { return c.textContent.trim() === 'Contura'; });
        if (k) k.click();
    }''')
    page.wait_for_timeout(2000)
    page.evaluate('''() => {
        var sel = document.getElementById('eld-mod-sel');
        if (!sel) return;
        for (var i = 0; i < sel.options.length; i++) {
            var tx = sel.options[i].text || '';
            if (tx.toLowerCase().indexOf('i8') >= 0) {
                sel.selectedIndex = i;
                sel.dispatchEvent(new Event('change'));
                return;
            }
        }
        if (sel.options.length > 1) {
            sel.selectedIndex = 1;
            sel.dispatchEvent(new Event('change'));
        }
    }''')
    page.wait_for_timeout(600)
    page.evaluate('''() => {
        var r = document.querySelector('input[name="rokkanal"][value="invandig"]');
        if (r) { r.checked = true; eldUpdateRokkanal(); }
    }''')
    page.wait_for_timeout(400)
    page.evaluate('''() => {
        var bk = document.getElementById('eld-barande-konstruktion');
        if (bk) bk.value = 'betongplatta';
        var fo = document.getElementById('eld-forbranningsluft');
        if (fo) fo.value = 'rumsluft';
        var f = document.getElementById('eld-montor-firma');
        if (f) f.value = 'Montage AB';
    }''')
    page.evaluate("() => { eldWizStep(3); }")
    page.wait_for_timeout(1500)
    page.evaluate('''() => {
        var cvEl = document.getElementById('eld-canvas');
        if (!cvEl) return;
        // Placera eldstaden nara en yttervagg (hornet som ligger langst fran nocklinjen)
        var steps = 20;
        for (var j = 1; j < steps; j++) {
            for (var i = 1; i < steps; i++) {
                var xm = eldBW * i / steps;
                var ym = eldBH * j / steps;
                if (eldPtInPoly(xm, ym)) {
                    eldPlacement = { x: xm, y: ym };
                    if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
                    return;
                }
            }
        }
    }''')
    page.wait_for_timeout(300)
    page.evaluate("() => { eldWizStep(4); }")
    page.wait_for_timeout(3500)


def _rapport_text(page):
    data = page.evaluate('''() => {
        var so = document.getElementById('eld-skorsten-over-nock-m');
        var sor = document.getElementById('eld-skorsten-over-nock-r');
        var rad = document.getElementById('eld-skorsten-rad');
        var aktivt = null;
        var ids = ['eldp1', 'eldp2', 'eldp3', 'eldp4f', 'eldp4'];
        for (var i = 0; i < ids.length; i++) {
            var el = document.getElementById(ids[i]);
            if (el && el.classList.contains('active')) { aktivt = ids[i]; break; }
        }
        return {
            dolt_text: so ? so.value : null,
            reglage: sor ? sor.value : null,
            rad_text: rad ? rad.textContent : null,
            aktivt_steg: aktivt
        };
    }''')
    print('aktivt_steg:', data['aktivt_steg'])
    print('rad_text:', data['rad_text'])
    print('dolt_text:', data['dolt_text'])
    print('reglage:', data['reglage'])


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        p = ctx.new_page()
        _mocka(p)
        _exekvera(p)
        p.locator('#eld-fv-img').scroll_into_view_if_needed(timeout=5000)
        p.wait_for_timeout(500)
        skarm = os.path.join(UT, 'steg4_invandig_dator.png')
        p.screenshot(path=skarm, full_page=True)
        print('Sparad:', skarm)
        _rapport_text(p)
        br.close()


if __name__ == '__main__':
    main()
