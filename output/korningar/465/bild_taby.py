"""Sess 465: bilder via riktiga flodet for Taby LAHALL 12:9 + Contura i8 + invandig.

Loggar varje /api/eldstad/fasad_forhandsvisning-anrop (kropp+svar) for dator (1440x900)
och iPhone (390x844). Sparar fasad_dator_1440.png och fasad_iphone.png i output/e2e_465/.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
UT = '/Users/max/StartKlart/output/e2e_465'
os.makedirs(UT, exist_ok=True)


def _hook_logg(page, bucket):
    page.evaluate('''() => {
        var orig = window.fetch;
        window._fvReqs = [];
        window.fetch = function(url, opts) {
            var u = typeof url === 'string' ? url : (url && url.url) || '';
            if (u.indexOf('fasad_forhandsvisning') > -1) {
                var ent = {};
                try {
                    if (opts && opts.body && opts.body.entries) {
                        for (var e of opts.body.entries()) {
                            if (typeof e[1] === 'string') ent[e[0]] = e[1];
                            else ent[e[0]] = '[File:' + (e[1] && e[1].name) + ']';
                        }
                    }
                } catch (err) {}
                var _entStr = JSON.stringify(ent);
                var _t0 = Date.now();
                var _p = orig.apply(this, arguments);
                return _p.then(function(r) {
                    return r.clone().text().then(function(t) {
                        window._fvReqs.push({
                            status: r.status, dt_ms: Date.now() - _t0,
                            body: _entStr, respLen: t.length,
                            respSample: t.slice(0, 400)});
                        return r;
                    });
                });
            }
            return orig.apply(this, arguments);
        };
    }''')


def _exekvera_flode(page):
    page.goto(URL, wait_until='networkidle')
    page.evaluate("() => { startEldstad(); eldWizStep(1); }")
    page.wait_for_timeout(300)
    page.select_option('#eld-kommun', label='T\u00e4by')
    page.wait_for_timeout(300)
    page.fill('#eld-trakt', 'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    _hook_logg(page, 'fv')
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
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', timeout=10000)
    page.click('#eld-atgard button[data-value="installation"]')
    page.wait_for_timeout(300)
    page.wait_for_timeout(2500)
    ok = page.evaluate('''() => {
        var cards = document.querySelectorAll('.brand-card');
        var k = Array.from(cards).find(function(c) { return c.textContent.trim() === 'Contura'; });
        if (k) { k.click(); return true; }
        return false;
    }''')
    if not ok:
        print('FEL: Contura-kort inte synligt')
        return
    page.wait_for_timeout(2000)
    valt = page.evaluate('''() => {
        var sel = document.getElementById('eld-mod-sel');
        if (!sel) return null;
        for (var i = 0; i < sel.options.length; i++) {
            var tx = sel.options[i].text || '';
            if (tx.toLowerCase().indexOf('i8') >= 0) {
                sel.selectedIndex = i;
                sel.dispatchEvent(new Event('change'));
                return tx;
            }
        }
        if (sel.options.length > 1) {
            sel.selectedIndex = 1;
            sel.dispatchEvent(new Event('change'));
            return sel.options[1].text;
        }
        return null;
    }''')
    print('Vald modell:', valt)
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
    page.wait_for_timeout(2500)


def _skarmbild(page, filnamn):
    page.locator('#eld-fv-img').scroll_into_view_if_needed(timeout=5000)
    page.wait_for_timeout(500)
    skarm = os.path.join(UT, filnamn)
    page.screenshot(path=skarm, full_page=True)
    print('Sparad:', skarm)


def _dump_loggar(page, prefix):
    reqs = page.evaluate('() => window._fvReqs || []')
    with open(os.path.join(UT, prefix + '_fv_calls.json'), 'w') as f:
        json.dump(reqs, f, indent=2, ensure_ascii=False)
    print(prefix, 'fasad-anrop:', len(reqs))
    for i, r in enumerate(reqs):
        print('  %d] status=%s dt=%sms body=%s' % (i, r['status'], r['dt_ms'], r['body'][:200]))
        if r['status'] >= 400:
            print('    resp:', r['respSample'])
    stegmatare = page.evaluate('''() => {
        var ids = ['eldl1', 'eldl2', 'eldl3', 'eldlf', 'eldl4'];
        var r = [];
        for (var i = 0; i < ids.length; i++) {
            var el = document.getElementById(ids[i]);
            if (!el) continue;
            r.push({id: ids[i], text: el.textContent.trim(), cls: el.className});
        }
        var p4f = document.getElementById('eldp4f');
        r.push({panel_eldp4f: p4f ? p4f.className : 'saknas'});
        return r;
    }''')
    print(prefix, 'stegmatare:', stegmatare)
    reglage = page.evaluate('''() => {
        var so = document.getElementById('eld-skorsten-over-nock-m');
        var fvimg = document.getElementById('eld-fv-img');
        var vh = document.getElementById('eld-vagghojd-m');
        var tl = document.getElementById('eld-taklutning-grader');
        var nh = document.getElementById('eld-nockhojd-m');
        return {
            vagghojd_m: vh ? vh.value : null,
            taklutning: tl ? tl.value : null,
            nockhojd: nh ? nh.value : null,
            skorsten_over_nock: so ? so.value : null,
            fv_img_src: fvimg ? fvimg.src.slice(0, 80) : null,
            fv_img_visible: fvimg ? fvimg.style.display !== 'none' : null,
            fv_img_natural: fvimg ? fvimg.naturalWidth : null,
        };
    }''')
    print(prefix, 'reglage/fv:', reglage)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        p = ctx.new_page()
        _exekvera_flode(p)
        _dump_loggar(p, 'dator')
        _skarmbild(p, 'fasad_dator_1440.png')

        ctx2 = br.new_context(viewport={'width': 390, 'height': 844},
                               device_scale_factor=3, is_mobile=True,
                               has_touch=True,
                               user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) '
                                          'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 '
                                          'Mobile/15E148 Safari/604.1')
        p2 = ctx2.new_page()
        _exekvera_flode(p2)
        _dump_loggar(p2, 'iphone')
        _skarmbild(p2, 'fasad_iphone.png')

        br.close()


if __name__ == '__main__':
    main()
