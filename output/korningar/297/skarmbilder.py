# -*- coding: utf-8 -*-
'''Session 297: skarmbild av steg 2 (eldstad) med Jotul F 100 ECO.2 LL vald,
sa att rokror-raden "Rokrorsdiameter 150 mm (125 mm gar ocksa enligt tillverkaren)"
syns. Dator + iPhone.'''
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_UT = pathlib.Path(__file__).resolve().parent
_KOD = 'bild292'


def _ny_ctx(pw, viewport):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=viewport)
    return br, ctx


def _goto(page, url):
    for i in range(4):
        try:
            page.goto(url, timeout=20000, wait_until='domcontentloaded')
            return
        except Exception:
            if i == 3:
                raise
            time.sleep(1.0)


def _logga_in(page):
    r = page.evaluate(
        'async (k) => { const r = await fetch("/api/pilot/kod",'
        ' {method:"POST",credentials:"same-origin",'
        'headers:{"Content-Type":"application/json"},'
        'body: JSON.stringify({kod:k})}); return r.status; }', _KOD)
    assert r == 200, r


def _valj_f100(page):
    page.evaluate('() => startEldstad()')
    page.wait_for_selector('#view-eldstad', state='visible', timeout=10000)
    page.evaluate('() => { eldData = {bygg_byggnad: null}; eldWizStep(2); }')
    page.wait_for_selector('#eldp2.active', state='visible', timeout=5000)
    page.wait_for_function(
        '() => (ELD_VARUMARKEN||[]).length > 0',
        timeout=10000)
    page.evaluate(
        '() => { var b=[].slice.call(document.querySelectorAll("#eld-brand-grid .brand-card"))'
        '.find(c => c.textContent.trim().toLowerCase() === "j\\u00f8tul"); if(b) b.click(); }')
    page.wait_for_function(
        '() => (ELD_MODELLER||[]).some(m => m.visningsnamn === "F 100 ECO.2 LL")',
        timeout=10000)
    page.evaluate(
        '() => { var sel=document.getElementById("eld-mod-sel");'
        ' var idx=(ELD_MODELLER||[]).findIndex(m => m.visningsnamn === "F 100 ECO.2 LL");'
        ' sel.value = String(idx);'
        ' if (typeof eldModChange === "function") eldModChange();'
        ' else sel.dispatchEvent(new Event("change")); }')
    page.wait_for_selector('#eld-rokror-forifylld', state='visible',
                            timeout=10000)
    page.wait_for_function(
        '() => { var t=document.getElementById("eld-rokror-forifylld-text");'
        ' return t && t.textContent.indexOf("125 mm g\\u00e5r ocks\\u00e5") >= 0; }',
        timeout=5000)


def _bild(page, path):
    el = page.query_selector('#eld-rokror-forifylld')
    if el is not None:
        el.scroll_into_view_if_needed()
    time.sleep(0.3)
    page.screenshot(path=path, full_page=True)


def main():
    _UT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        for vp, namn in (({'width': 1280, 'height': 900}, 'dator'),
                          ({'width': 390, 'height': 844}, 'iphone')):
            br, ctx = _ny_ctx(pw, vp)
            page = ctx.new_page()
            _goto(page, _URL + '/')
            try:
                page.wait_for_selector('#pilot-kodruta', state='visible',
                                        timeout=3000)
                _logga_in(page)
                page.reload()
            except Exception:
                pass
            try:
                _valj_f100(page)
            except Exception as e:
                print('fel %s: %s' % (namn, e))
            _bild(page, str(_UT / ('f100_rokror_%s.png' % namn)))
            br.close()
    for p in sorted(_UT.glob('*.png')):
        print('%s %d bytes' % (p.name, p.stat().st_size))


if __name__ == '__main__':
    sys.exit(main())
