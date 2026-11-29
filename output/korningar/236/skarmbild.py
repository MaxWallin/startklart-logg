# -*- coding: utf-8 -*-
'''Session 236 NK: skarmbilder av rivningens och eldstadens kartsteg
med Osteraker 0117 MARGRETELUND 13:4.
'''
import os
import sys
from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def ta_rivning(p, viewport, suffix):
    ctx = p.chromium.launch(channel='chrome', headless=True)
    ctx2 = ctx.new_context(viewport=viewport)
    page = ctx2.new_page()
    page.on('console', lambda m: print('CONSOLE', suffix, m.type, m.text))
    page.on('pageerror', lambda e: print('PAGEERROR', suffix, str(e)))
    page.on('response', lambda r: (print('RES404', suffix, r.status, r.url)
                                    if r.status >= 400 else None))
    page.goto(URL, wait_until='domcontentloaded', timeout=60000)
    page.wait_for_timeout(400)
    page.evaluate('''() => {
        startRivning();
        document.getElementById('rv-kommun').value = '\u00d6ster\u00e5ker';
        document.getElementById('rv-trakt').value = 'MARGRETELUND';
        document.getElementById('rv-block').value = '13';
        document.getElementById('rv-enhet').value = '4';
        rvSearch();
    }''')
    try:
        page.wait_for_selector('#rv-map .leaflet-container', timeout=30000)
        page.wait_for_timeout(3000)
    except Exception:
        page.wait_for_timeout(10000)
    diag = page.evaluate('''() => {
        var m = document.getElementById('rv-map');
        var err = null;
        try {
            if (!window.rvMap) {
                window._dbgMap = L.map('rv-map', {zoomControl: true}).setView([59.33, 18.07], 15);
            }
        } catch (e) { err = String(e); }
        return {
            rvDataByggnader: (window.rvData && rvData.byggnader) ? rvData.byggnader.length : -1,
            LDefined: typeof L,
            hasRvMapChild: !!document.querySelector('#rv-map .leaflet-container'),
            rvMapInit: window.rvMapInit,
            wp2Active: document.getElementById('wp2').className.indexOf('active') > -1,
            rvMapInnerLen: m ? m.innerHTML.length : -1,
            rvMapClass: m ? m.className : '',
            rvMapHeight: m ? m.offsetHeight : -1,
            rvMapWidth: m ? m.offsetWidth : -1,
            dbgErr: err,
        };
    }''')
    print('DIAG', suffix, diag)
    out = os.path.join(UT, 'rivning_karta_' + suffix + '.png')
    page.screenshot(path=out, full_page=False)
    print('skrev', out)
    ctx.close()


def ta_eldstad(p, viewport, suffix):
    ctx = p.chromium.launch(channel='chrome', headless=True)
    ctx2 = ctx.new_context(viewport=viewport)
    page = ctx2.new_page()
    page.goto(URL, wait_until='domcontentloaded', timeout=60000)
    page.wait_for_timeout(400)
    page.evaluate('''() => {
        startEldstad && startEldstad();
        var k = document.getElementById('eld-kommun');
        var t = document.getElementById('eld-trakt');
        var b = document.getElementById('eld-block');
        var e = document.getElementById('eld-enhet');
        if (k) k.value = '\u00d6ster\u00e5ker';
        if (t) t.value = 'MARGRETELUND';
        if (b) b.value = '13';
        if (e) e.value = '4';
        var btn = document.querySelector('#view-eldstad .btn-primary');
        if (btn) btn.click();
    }''')
    page.wait_for_timeout(5000)
    out = os.path.join(UT, 'eldstad_steg_' + suffix + '.png')
    page.screenshot(path=out, full_page=False)
    print('skrev', out)
    ctx.close()


def main():
    with sync_playwright() as p:
        ta_rivning(p, {'width': 1280, 'height': 900}, 'desktop')
        ta_rivning(p, {'width': 390, 'height': 844}, 'mobil')
        ta_eldstad(p, {'width': 1280, 'height': 900}, 'desktop')
        ta_eldstad(p, {'width': 390, 'height': 844}, 'mobil')


if __name__ == '__main__':
    sys.exit(main())
