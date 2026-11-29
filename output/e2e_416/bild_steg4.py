# -*- coding: utf-8 -*-
'''Session 416 - bild av fasadsteget via riktig wizard-flode.

Kravs: lokal server pa localhost:8000 med KUNDFLODE=1.
Anvander LAHALL 12:9 (0160 Taby). Dator 1440x900. Mitt och nocklinje.
Via riktigt flode sa nockhojden fylls i av /api/eldstad/fasad_forhandsvisning
response-handler (eld-nockhojd-m value satts) och raden visar siffra.
'''
import os

from playwright.sync_api import sync_playwright


OUT_DIR = os.path.dirname(os.path.abspath(__file__))
URL = 'http://127.0.0.1:8000'


def _kor(nocklinje):
    suffix = 'nocklinje' if nocklinje else 'mitt'
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        page.set_default_timeout(60000)
        page.goto(URL, timeout=60000, wait_until='load')
        page.evaluate('() => { try { localStorage.clear(); } catch(e){} }')
        page.evaluate('() => { startEldstad(); }')
        page.wait_for_selector('#eldp1', state='visible')
        page.fill('#eld-trakt', 'LAH\u00c4LL')
        page.fill('#eld-nummer', '12:9')
        page.click('#eld-btn-sok')
        page.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok')"
            ".classList.contains('hidden')", timeout=30000)
        page.evaluate('''(function(){
            var onProp = (eldData.byggnader || [])
                .map(function(b, i) { return {b: b, i: i}; })
                .filter(function(x) { return x.b.on_property; });
            onProp.sort(function(a, b) {
                return (b.b.area_kvm || 0) - (a.b.area_kvm || 0);
            });
            if (onProp.length === 0) return;
            var layers = eldMapLayers || {bldgs: []};
            var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
            _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
        })()''')
        page.click('#eld-steg1-nasta')
        page.wait_for_selector('#eldp2.active', state='visible', timeout=15000)
        page.wait_for_function(
            "() => document.querySelectorAll("
            "'#eld-brand-grid .brand-card:not(.brand-card-annan)').length > 0",
            timeout=15000)
        page.evaluate('''() => {
            var cards = Array.from(document.querySelectorAll(
                '#eld-brand-grid .brand-card:not(.brand-card-annan)'));
            if (cards.length === 0) return;
            if (typeof eldBrandSelect === 'function')
                eldBrandSelect(cards[0].textContent.trim(), cards[0]);
        }''')
        page.wait_for_function(
            "() => { var ms = document.getElementById('eld-mod-sel'); "
            "return ms && Array.from(ms.options).some("
            "function(o){return o.value;}); }", timeout=15000)
        page.evaluate('''() => {
            var ms = document.getElementById('eld-mod-sel');
            var opts = Array.from(ms.options).filter(
                function(o){return o.value;});
            if (opts.length === 0) return;
            ms.value = opts[0].value;
            if (typeof eldModChange === 'function') eldModChange();
            ms.dispatchEvent(new Event('change', {bubbles: true}));
        }''')
        page.wait_for_timeout(500)
        page.check('input[name="rokkanal"][value="befintlig"]')
        loc = page.locator('#eld-montor-firma')
        if loc.count() > 0 and loc.first.is_visible():
            loc.first.fill('Testfirma AB')
        for fid, v in [('#eld-montor-namn', 'Test Testsson'),
                        ('#eld-montor-telefon', '0701234567')]:
            loc = page.locator(fid)
            if loc.count() > 0 and loc.first.is_visible():
                loc.first.fill(v)
        page.evaluate('''() => {
            var grid = document.getElementById('eld-brand-grid');
            if (grid && !grid.querySelector('.brand-card.active')) {
                var cards = grid.querySelectorAll(
                    '.brand-card:not(.brand-card-annan)');
                if (cards.length > 0) cards[0].classList.add('active');
            }
            var bk = document.getElementById('eld-barande-konstruktion');
            if (bk && bk.offsetParent !== null && !bk.value) {
                bk.value = 'betongplatta';
                bk.dispatchEvent(new Event('change', {bubbles: true}));
            }
            var fl = document.getElementById('eld-forbranningsluft');
            if (fl && fl.offsetParent !== null && !fl.value) {
                fl.value = 'rumsluft';
                fl.dispatchEvent(new Event('change', {bubbles: true}));
            }
            var rr = document.getElementById('eld-rokror-diam');
            if (rr && !rr.value) {
                rr.style.display = '';
                rr.value = '150';
                rr.dispatchEvent(new Event('input', {bubbles: true}));
                rr.dispatchEvent(new Event('change', {bubbles: true}));
            }
        }''')
        page.wait_for_timeout(300)
        page.evaluate('''() => {
            try { if (typeof eldGoToPlacering === 'function')
                eldGoToPlacering(); } catch(e) {}
        }''')
        page.wait_for_selector('#eldp3.active', state='visible', timeout=30000)
        if nocklinje:
            page.evaluate('''(function(){
                if (!eldLocalCoords || eldLocalCoords.length === 0) return;
                var xs = eldLocalCoords.map(function(p){return p[0];});
                var ys = eldLocalCoords.map(function(p){return p[1];});
                var minx = Math.min.apply(null, xs);
                var maxx = Math.max.apply(null, xs);
                var miny = Math.min.apply(null, ys);
                var maxy = Math.max.apply(null, ys);
                var cx = (minx + maxx) / 2;
                var cy = (miny + maxy) / 2;
                var off = (maxx - minx) * 0.15;
                eldPlacement = { x: cx + off, y: cy };
                eldRiktningGrad = eldAutoRiktning(
                    eldPlacement.x, eldPlacement.y);
                if (typeof eldRitaFloorplan === 'function') eldRitaFloorplan();
                if (typeof eldZoner === 'function') eldZoner();
                if (typeof eldUppdateraKnappar === 'function')
                    eldUppdateraKnappar();
            })()''')
        else:
            page.evaluate('''(function(){
                if (!eldLocalCoords || eldLocalCoords.length === 0) return;
                var xs = eldLocalCoords.map(function(p){return p[0];});
                var ys = eldLocalCoords.map(function(p){return p[1];});
                var cx = (Math.min.apply(null, xs) +
                          Math.max.apply(null, xs)) / 2;
                var cy = (Math.min.apply(null, ys) +
                          Math.max.apply(null, ys)) / 2;
                eldPlacement = { x: cx, y: cy };
                eldRiktningGrad = eldAutoRiktning(
                    eldPlacement.x, eldPlacement.y);
                if (typeof eldRitaFloorplan === 'function') eldRitaFloorplan();
                if (typeof eldZoner === 'function') eldZoner();
                if (typeof eldUppdateraKnappar === 'function')
                    eldUppdateraKnappar();
            })()''')
        page.wait_for_timeout(500)
        page.evaluate('() => { eldWizStep(4); }')
        page.wait_for_selector('#eldp4f.active', state='visible',
                                 timeout=15000)
        page.wait_for_function(
            "() => { var img = document.getElementById('eld-fv-img'); "
            " var status = document.getElementById('eld-fv-status'); "
            " return img && img.src && "
            " img.src.indexOf('data:image/png') === 0 "
            " && status && "
            " status.textContent.indexOf('Uppdaterad') >= 0; }",
            timeout=30000)
        page.wait_for_timeout(300)
        rad = page.evaluate(
            "() => document.getElementById('eld-nockhojd-rad').textContent")
        print('  nockhojd_rad:', rad)
        elt = page.locator('#eldp4f')
        if elt.count() > 0:
            ut = os.path.join(OUT_DIR, 'steg4_dator_%s_panel.png' % suffix)
            elt.first.screenshot(path=ut)
            print('  skrev', ut)
        br.close()


def main():
    print('== Fasadsteg: mitt (dator 1440x900) ==')
    _kor(nocklinje=False)
    print('== Fasadsteg: nocklinje (dator 1440x900) ==')
    _kor(nocklinje=True)


if __name__ == '__main__':
    main()
