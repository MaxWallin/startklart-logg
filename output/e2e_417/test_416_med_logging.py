# -*- coding: utf-8 -*-
'''Kopia av tests/test_rattning_416.py med request-logging.
Loggar alla natverksanrop som gar utanfor 127.0.0.1 / localhost
samt misslyckade anrop.'''
import io
import json
import os
import sys
import urllib.request
from unittest.mock import patch

import pytest

os.environ.setdefault('LM_CLIENT_ID', 'dummy')
os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
os.environ.setdefault('STORAGE_BACKEND', 'local')

_URL = 'http://localhost:8000'
_LOGG_PATH = os.path.join(os.path.dirname(__file__), 'natverk.log')

try:
    from playwright.sync_api import sync_playwright as _sync_playwright
    _HAS_PW = True
except ImportError:
    _HAS_PW = False


def _server_up():
    if not _HAS_PW:
        return False
    try:
        urllib.request.urlopen(_URL + '/health', timeout=2)
        return True
    except Exception:
        return False


_SKIP = pytest.mark.skipif(not _server_up(),
                            reason='kravs: localhost:8000 + playwright')


def _blockera_externa(p):
    p.route('**/unpkg.com/**', lambda r: r.fulfill(
        status=200, content_type='text/plain', body=''))
    p.route('**/tile.openstreetmap.org/**', lambda r: r.fulfill(
        status=204, body=''))
    p.route('**://*.openstreetmap.org/**', lambda r: r.fulfill(
        status=204, body=''))


def _logga(rad):
    with open(_LOGG_PATH, 'a', encoding='utf-8') as f:
        f.write(rad + '\n')


def _koppla_logg(p, prefix):
    def _ar_lokalt(url):
        return ('127.0.0.1' in url or 'localhost' in url
                or url.startswith('data:') or url.startswith('about:')
                or url.startswith('blob:'))

    def on_request(req):
        if not _ar_lokalt(req.url):
            _logga('%s REQ %s %s' % (prefix, req.method, req.url))

    def on_requestfailed(req):
        if not _ar_lokalt(req.url):
            _logga('%s FAIL %s %s %s' % (
                prefix, req.method, req.url, req.failure or ''))

    def on_response(resp):
        if not _ar_lokalt(resp.url) and resp.status >= 400:
            _logga('%s RESP %d %s' % (prefix, resp.status, resp.url))

    p.on('request', on_request)
    p.on('requestfailed', on_requestfailed)
    p.on('response', on_response)


def _oppna_till_steg4(p):
    p.goto(_URL, timeout=60000, wait_until='load')
    p.evaluate('() => { try { localStorage.clear(); } catch(e){} }')
    p.evaluate('() => { startEldstad(); }')
    p.wait_for_selector('#eldp1', state='visible')
    p.fill('#eld-trakt', 'LAH\u00c4LL')
    p.fill('#eld-nummer', '12:9')
    p.click('#eld-btn-sok')
    p.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok')"
        ".classList.contains('hidden')",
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
    p.wait_for_function(
        "() => document.querySelectorAll("
        "'#eld-brand-grid .brand-card:not(.brand-card-annan)').length > 0",
        timeout=15000)
    p.evaluate('''() => {
        var cards = Array.from(document.querySelectorAll(
            '#eld-brand-grid .brand-card:not(.brand-card-annan)'));
        if (cards.length === 0) return;
        if (typeof eldBrandSelect === 'function')
            eldBrandSelect(cards[0].textContent.trim(), cards[0]);
    }''')
    p.wait_for_function(
        "() => { var ms = document.getElementById('eld-mod-sel'); "
        " return ms && Array.from(ms.options).some("
        "function(o){return o.value;}); }",
        timeout=15000)
    p.evaluate('''() => {
        var ms = document.getElementById('eld-mod-sel');
        var opts = Array.from(ms.options).filter(function(o){return o.value;});
        if (opts.length === 0) return;
        ms.value = opts[0].value;
        if (typeof eldModChange === 'function') eldModChange();
        ms.dispatchEvent(new Event('change', {bubbles: true}));
    }''')
    p.wait_for_timeout(500)
    p.check('input[name="rokkanal"][value="befintlig"]')
    loc = p.locator('#eld-montor-firma')
    if loc.count() > 0 and loc.first.is_visible():
        loc.first.fill('Testfirma AB')
    for fid, v in [('#eld-montor-namn', 'Test Testsson'),
                    ('#eld-montor-telefon', '0701234567')]:
        loc = p.locator(fid)
        if loc.count() > 0 and loc.first.is_visible():
            loc.first.fill(v)
    p.evaluate('''() => {
        var grid = document.getElementById('eld-brand-grid');
        if (!grid) return;
        if (!grid.querySelector('.brand-card.active')) {
            var cards = grid.querySelectorAll(
                '.brand-card:not(.brand-card-annan)');
            if (cards.length > 0) {
                cards.forEach(function(c){c.classList.remove('active');});
                cards[0].classList.add('active');
            }
        }
    }''')
    p.evaluate('''() => {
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
    p.wait_for_timeout(300)
    diag = p.evaluate('''() => {
        var v = null, err = null;
        try { v = eldValideraSteg2(); } catch (e) { err = String(e); }
        var ok = false;
        try { if (typeof eldGoToPlacering === 'function')
                eldGoToPlacering();
            ok = document.getElementById('eldp3') &&
                 document.getElementById('eldp3').classList.contains('active');
        } catch (e) { err = String(e); }
        return {valid: v, ok: ok, err: err,
                cls: document.getElementById('eldp3').className,
                coords: (typeof eldLocalCoords !== 'undefined' &&
                         eldLocalCoords) ? eldLocalCoords.length : null};
    }''')
    assert diag.get('ok'), repr(diag)
    p.wait_for_function(
        "() => document.getElementById('eldp3').classList.contains('active')",
        timeout=15000)
    p.evaluate('''(function(){
        if (!eldLocalCoords || eldLocalCoords.length === 0) return;
        var xs = eldLocalCoords.map(function(p){return p[0];});
        var ys = eldLocalCoords.map(function(p){return p[1];});
        var cx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2;
        var cy = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
        eldPlacement = { x: cx, y: cy };
        eldRiktningGrad = eldAutoRiktning(eldPlacement.x, eldPlacement.y);
        if (typeof eldRitaFloorplan === 'function') eldRitaFloorplan();
        if (typeof eldZoner === 'function') eldZoner();
        if (typeof eldUppdateraKnappar === 'function') eldUppdateraKnappar();
    })()''')
    p.wait_for_timeout(300)
    p.evaluate('() => { eldWizStep(4); }')
    p.wait_for_selector('#eldp4f.active', state='visible', timeout=15000)
    p.wait_for_function(
        "() => { var img = document.getElementById('eld-fv-img'); "
        " var status = document.getElementById('eld-fv-status'); "
        " return img && img.src && img.src.indexOf('data:image/png') === 0 "
        " && status && status.textContent.indexOf('Uppdaterad') >= 0; }",
        timeout=30000)
    p.wait_for_timeout(200)


@_SKIP
def test_logga_natverk_vid_nockhojd_rad():
    try:
        os.remove(_LOGG_PATH)
    except FileNotFoundError:
        pass
    with _sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        p = ctx.new_page()
        p.set_default_timeout(60000)
        _koppla_logg(p, 'nock1')
        _blockera_externa(p)
        try:
            _oppna_till_steg4(p)
            txt = p.evaluate(
                "() => document.getElementById('eld-nockhojd-rad').textContent")
            _logga('nock1 TXT %s' % repr(txt))
        finally:
            br.close()
