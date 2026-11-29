# -*- coding: utf-8 -*-
'''Session 412 — bild av fasadsteget (steg 4) via Playwright.

Kravs:
  - Lokal server pa localhost:8000 med KUNDFLODE=1
  - google-chrome via playwright (channel='chrome')

Anvander LAHALL 12:9 (0160 Taby). Placerar eldstaden mitt i byggnaden
och tar en screenshot av fasadsteget.
'''
import os
import sys
import time

sys.path.insert(0, os.path.abspath('.'))

from playwright.sync_api import sync_playwright


OUT_DIR = 'output/e2e_412'
URL = 'http://127.0.0.1:8000'


def _write_bild(page, filnamn, full_page=True):
    path = os.path.join(OUT_DIR, filnamn)
    page.screenshot(path=path, full_page=full_page)
    print('  skrev', path)


def kor(nocklinje=False):
    suffix = 'nocklinje' if nocklinje else 'mitt'
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', headless=True)
        ctx = browser.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        page.set_default_timeout(60000)
        page.goto(URL, timeout=60000, wait_until='load')
        page.evaluate('() => { try { localStorage.clear(); } catch(e){} }')

        # Starta eldstads-wizard
        page.evaluate('() => { startEldstad(); }')
        page.wait_for_selector('#eldp1', state='visible')

        # Steg 1: kommun 0160 ar forifylld
        page.fill('#eld-trakt', 'LAH\u00c4LL')
        page.fill('#eld-nummer', '12:9')
        page.click('#eld-btn-sok')
        page.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
            timeout=30000)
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

        # Steg 2: valj varumarkeskort och modell
        page.wait_for_selector('#eld-brand-grid .brand-card:not(.brand-card-annan)',
                                state='attached', timeout=15000)
        page.wait_for_function(
            "() => document.querySelectorAll('#eld-brand-grid .brand-card:not(.brand-card-annan)').length > 0",
            timeout=15000)
        brand_namn = page.evaluate('''() => {
            var cards = Array.from(document.querySelectorAll('#eld-brand-grid .brand-card:not(.brand-card-annan)'));
            if (cards.length === 0) return null;
            var v = cards[0].textContent.trim();
            if (typeof eldBrandSelect === 'function') eldBrandSelect(v, cards[0]);
            return v;
        }''')
        print('  valt varumarke:', brand_namn)
        # Vanta tills #eld-mod-sel har optioner
        page.wait_for_function(
            "() => { var ms = document.getElementById('eld-mod-sel'); "
            " return ms && Array.from(ms.options).some(function(o){return o.value;}); }",
            timeout=15000)
        modell = page.evaluate('''() => {
            var ms = document.getElementById('eld-mod-sel');
            if (!ms) return null;
            var opts = Array.from(ms.options).filter(function(o){return o.value;});
            if (opts.length === 0) return null;
            ms.value = opts[0].value;
            if (typeof eldModChange === 'function') eldModChange();
            ms.dispatchEvent(new Event('change', {bubbles: true}));
            return opts[0].textContent;
        }''')
        print('  vald modell:', modell)
        page.wait_for_timeout(500)

        # Rokkanal
        page.check('input[name="rokkanal"][value="befintlig"]')
        # Montor (firma alltid synlig; kontakt-uppgifter visas bara utan KUNDFLODE)
        page.fill('#eld-montor-firma', 'Testfirma AB')
        for falt_id, varde in [
                ('#eld-montor-namn', 'Test Testsson'),
                ('#eld-montor-telefon', '0701234567')]:
            loc = page.locator(falt_id)
            if loc.count() > 0 and loc.first.is_visible():
                loc.first.fill(varde)

        # Se till att brand card ar aktiv (nagonting i eldModChange kan ha
        # tagit bort aktiv-klassen)
        page.evaluate('''() => {
            var grid = document.getElementById('eld-brand-grid');
            if (!grid) return;
            if (!grid.querySelector('.brand-card.active')) {
                var cards = grid.querySelectorAll('.brand-card:not(.brand-card-annan)');
                if (cards.length > 0) {
                    cards.forEach(function(c){c.classList.remove('active');});
                    cards[0].classList.add('active');
                }
            }
        }''')
        # Ge val for bärande konstruktion, förbränningsluft och säkerställ modell
        page.evaluate('''() => {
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
            var ms = document.getElementById('eld-mod-sel');
            if (ms && !ms.value) {
                var opts = Array.from(ms.options).filter(function(o){return o.value;});
                if (opts.length > 0) {
                    ms.value = opts[0].value;
                    ms.dispatchEvent(new Event('change', {bubbles: true}));
                }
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
        validator = page.evaluate('''() => {
            try {
                return eldValideraSteg2();
            } catch (e) { return String(e); }
        }''')
        print('  eldValideraSteg2 =', validator)
        if not validator:
            # Visa fel
            errs = page.evaluate('''() => {
                var out = [];
                ['eld-tillverkare-err', 'eld-modell-err', 'eld-brand-err',
                 'eld-mod-sel-err', 'eld-barande-err', 'eld-forbrann-err',
                 'eld-rokror-diam-err'].forEach(function(id) {
                    var e = document.getElementById(id);
                    if (e && e.style.display !== 'none') out.push(id + ': ' + (e.textContent||''));
                });
                return out;
            }''')
            print('  fel:', errs)
        ok = page.evaluate('''() => {
            try {
                if (typeof eldGoToPlacering === 'function') {
                    eldGoToPlacering();
                }
            } catch (e) { return String(e); }
            return document.getElementById('eldp3') &&
                   document.getElementById('eldp3').classList.contains('active');
        }''')
        print('  eldGoToPlacering aktiv ->', ok)
        if not ok:
            # Fallback: hoppa over validering
            page.evaluate("() => { eldWizStep(3); if (typeof eldInitCanvas === 'function') eldInitCanvas(); }")
        page.wait_for_selector('#eldp3.active', state='visible', timeout=30000)

        # Steg 3: placering. Byggnadens mitten hamtas ur eldLocalCoords.
        if nocklinje:
            # Placera pa nocklinjen (bredvid mitt, kortsidan ger nocklinje)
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
                // Nocklinje: vid 1/4 av kortsidan fran mitten langs langsida
                var off = (maxx - minx) * 0.15;
                eldPlacement = { x: cx + off, y: cy };
                eldRiktningGrad = eldAutoRiktning(eldPlacement.x, eldPlacement.y);
                if (typeof eldRitaFloorplan === 'function') eldRitaFloorplan();
                if (typeof eldZoner === 'function') eldZoner();
                if (typeof eldUppdateraKnappar === 'function') eldUppdateraKnappar();
            })()''')
        else:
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
                eldPlacement = { x: cx, y: cy };
                eldRiktningGrad = eldAutoRiktning(eldPlacement.x, eldPlacement.y);
                if (typeof eldRitaFloorplan === 'function') eldRitaFloorplan();
                if (typeof eldZoner === 'function') eldZoner();
                if (typeof eldUppdateraKnappar === 'function') eldUppdateraKnappar();
            })()''')
        page.wait_for_timeout(500)

        # Ga till steg 4 (fasadsteget)
        page.evaluate('() => { eldWizStep(4); }')
        page.wait_for_selector('#eldp4f.active', state='visible', timeout=15000)
        # Vanta tills forhandsvisningen har laddat
        page.wait_for_function(
            "() => { var img = document.getElementById('eld-fv-img'); "
            " var status = document.getElementById('eld-fv-status'); "
            " return img && img.src && img.src.indexOf('data:image/png') === 0 "
            " && status && status.textContent.indexOf('Uppdaterad') >= 0; }",
            timeout=30000)
        page.wait_for_timeout(500)

        # Screenshot av hela sidan och av bara eldp4f-sektionen
        _write_bild(page, 'steg4_%s_full.png' % suffix, full_page=True)
        elt = page.locator('#eldp4f')
        if elt.count() > 0:
            elt.first.screenshot(
                path=os.path.join(OUT_DIR, 'steg4_%s_panel.png' % suffix))
            print('  skrev', os.path.join(OUT_DIR, 'steg4_%s_panel.png' % suffix))

        # Hamta NVI-rad, skorstensrad och andra synliga rader
        rader = page.evaluate('''() => {
            var r = {};
            var sk = document.getElementById('eld-skorsten-rad');
            r.skorsten_rad = sk ? sk.textContent.trim() : null;
            var vh = document.getElementById('eld-vagghojd-rad');
            r.vagghojd_rad = vh ? vh.textContent.trim() : null;
            var tl = document.getElementById('eld-taklutning-rad');
            r.taklutning_rad = tl ? tl.textContent.trim() : null;
            var nk = document.getElementById('eld-nockhojd-rad');
            r.nockhojd_rad = nk ? nk.textContent.trim() : null;
            return r;
        }''')
        print('  rader:', rader)

        browser.close()


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print('== Fasadsteg: placering mitt ==')
    kor(nocklinje=False)
    print('== Fasadsteg: placering pa nocklinjen ==')
    kor(nocklinje=True)


if __name__ == '__main__':
    main()
