# -*- coding: utf-8 -*-
'''Session 425: Riktiga bilder av fasadsteget (steg 4) for befintlig
skorsten, genom Nasta-knapparna (aldrig tvingad .active pa en panel).

Kravs:
  - Lokal server pa localhost:8000 (KUNDFLODE i JS satts via _KUNDFLODE=true)
  - google-chrome via playwright (channel='chrome')

Tre tillstand: utan varde, 0,5 (gul varning), 1,5 (ingen varning).
Dator 1440x900 och iPhone 390x844.
'''
import json
import os

from playwright.sync_api import sync_playwright


URL = 'http://127.0.0.1:8000'
OUT_DIR = 'output/e2e_425'


def _blockera_externa(p):
    p.route('**/unpkg.com/**', lambda r: r.fulfill(
        status=200, content_type='text/plain', body=''))
    p.route('**/tile.openstreetmap.org/**', lambda r: r.fulfill(
        status=204, body=''))
    p.route('**://*.openstreetmap.org/**', lambda r: r.fulfill(
        status=204, body=''))
    p.route('**/api/mejl/status', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.route('**/api/actions/kommunkrav/**', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({
            'fasad_text': 'fasadritning',
            'fasadritning_niva_per_rokkanal': {
                'befintlig': 'kravs', 'invandig': 'kravs',
                'utanpaliggande': 'kravs'}})))


def _ga_till_steg4(p):
    p.goto(URL, timeout=60000, wait_until='load')
    p.evaluate('() => { try { localStorage.clear(); } catch(e){}'
               ' startEldstad(); _KUNDFLODE = true;'
               ' if (typeof eldStegmatareSynka === "function") eldStegmatareSynka(); }')
    p.wait_for_selector('#eldp1.active', state='visible')
    p.fill('#eld-trakt', 'LAH\u00c4LL')
    p.fill('#eld-nummer', '12:9')
    p.click('#eld-btn-sok')
    p.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
        timeout=30000)
    p.evaluate('''(function(){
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
    p.click('#eld-steg1-nasta')
    p.wait_for_selector('#eldp2.active', state='visible', timeout=15000)
    p.wait_for_selector(
        '#eld-brand-grid .brand-card:not(.brand-card-annan)',
        state='attached', timeout=15000)
    p.wait_for_timeout(500)
    p.locator('#eld-brand-grid .brand-card:not(.brand-card-annan)').first.click()
    p.wait_for_function(
        "() => { var ms = document.getElementById('eld-mod-sel');"
        " return ms && Array.from(ms.options).some(function(o){return o.value;}); }",
        timeout=15000)
    p.evaluate('''() => {
        var ms = document.getElementById('eld-mod-sel');
        var opts = Array.from(ms.options).filter(function(o){return o.value;});
        ms.value = opts[0].value;
        if (typeof eldModChange === 'function') eldModChange();
        ms.dispatchEvent(new Event('change', {bubbles: true}));
    }''')
    p.check('input[name="rokkanal"][value="befintlig"]')
    p.fill('#eld-montor-firma', 'Testfirma AB')
    p.evaluate('''() => {
        var bk = document.getElementById('eld-barande-konstruktion');
        if (bk && !bk.value) { bk.value = 'betongplatta';
            bk.dispatchEvent(new Event('change', {bubbles: true})); }
        var fl = document.getElementById('eld-forbranningsluft');
        if (fl && !fl.value) { fl.value = 'rumsluft';
            fl.dispatchEvent(new Event('change', {bubbles: true})); }
        var rr = document.getElementById('eld-rokror-diam');
        if (rr && !rr.value) { rr.style.display = ''; rr.value = '150';
            rr.dispatchEvent(new Event('change', {bubbles: true})); }
    }''')
    p.evaluate('() => { eldGoToPlacering(); }')
    p.wait_for_selector('#eldp3.active', state='visible', timeout=30000)
    p.evaluate('''(function(){
        if (!eldLocalCoords || eldLocalCoords.length === 0) return;
        var xs = eldLocalCoords.map(function(c){return c[0];});
        var ys = eldLocalCoords.map(function(c){return c[1];});
        var cx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2;
        var cy = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
        eldPlacement = {x: cx, y: cy};
        eldRiktningGrad = eldAutoRiktning(cx, cy);
        if (typeof eldRitaFloorplan === 'function') eldRitaFloorplan();
        if (typeof eldZoner === 'function') eldZoner();
        if (typeof eldUppdateraKnappar === 'function') eldUppdateraKnappar();
        if (typeof _eldSetInnervFinns === 'function') _eldSetInnervFinns('nej');
    })()''')
    p.locator('#eld-btn-gen').click()
    p.wait_for_selector('#eldp4f.active', state='visible', timeout=15000)
    p.wait_for_function(
        "() => { var img = document.getElementById('eld-fv-img');"
        " var s = document.getElementById('eld-fv-status');"
        " return img && img.src && img.src.indexOf('data:image/png') === 0"
        " && s && s.textContent.indexOf('Uppdaterad') >= 0; }",
        timeout=30000)
    p.wait_for_timeout(500)


def _satt_hojd(p, varde):
    if varde is None:
        p.evaluate('''() => {
            var bh = document.getElementById('eld-befintlig-hojd-m');
            if (bh) { bh.value = '';
                bh.dispatchEvent(new Event('input', {bubbles: true})); }
            eldFasadForhandsvisa();
        }''')
    else:
        p.evaluate('''(args) => {
            var bh = document.getElementById('eld-befintlig-hojd-m');
            bh.value = args.v;
            bh.dispatchEvent(new Event('input', {bubbles: true}));
            eldFasadForhandsvisa();
        }''', {'v': varde})
    p.wait_for_function(
        "() => { var s = document.getElementById('eld-fv-status');"
        " return s && s.textContent.indexOf('Uppdaterad') >= 0; }",
        timeout=30000)
    p.wait_for_timeout(400)


def kor(viewport, suffix):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport=viewport)
        p = ctx.new_page()
        p.set_default_timeout(60000)
        _blockera_externa(p)
        _ga_till_steg4(p)
        for label, varde in [('utan_varde', None), ('0_5', '0,5'), ('1_5', '1,5')]:
            _satt_hojd(p, varde)
            path = os.path.join(
                OUT_DIR,
                'fasadsteget_%s_befintlig_%s.png' % (suffix, label))
            p.screenshot(path=path, full_page=True)
            print('  skrev', path)
        br.close()


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print('== Dator 1440x900 ==')
    kor({'width': 1440, 'height': 900}, 'dator')
    print('== iPhone 390x844 ==')
    kor({'width': 390, 'height': 844}, 'iphone')


if __name__ == '__main__':
    main()
