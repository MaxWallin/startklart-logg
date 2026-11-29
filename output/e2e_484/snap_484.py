#!/usr/bin/env python3
'''Session 484: Playwright-skott av steg 3 och steg 4 efter fixet.
Kor med lokal server (KUNDFLODE=1), kommer at steg 3 via direkt
state-injektion (bypass Leaflet) och till steg 4 via eldWizStep(4).'''
import os
import sys
import urllib.request
from playwright.sync_api import sync_playwright


UT = os.path.dirname(os.path.abspath(__file__))
URL = 'http://localhost:8000'


def _mocka(p):
    p.route('**/unpkg.com/**', lambda r: r.abort())
    p.route('**/tile.openstreetmap.org/**', lambda r: r.abort())
    p.route('**/ortofoto*', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body='{"image":"/static/favicon.ico","bounds":[[0,0],[1,1]]}'))


def _goto_oster(p):
    p.goto(URL, wait_until='domcontentloaded', timeout=60000)
    p.evaluate("() => { startEldstad(); eldWizStep(1); }")
    p.wait_for_timeout(400)
    p.select_option('#eld-kommun', label=u'T\u00e4by')
    p.fill('#eld-trakt', u'LAH\u00c4LL')
    p.fill('#eld-nummer', '12:9')
    p.click('#eld-btn-sok')
    p.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
        timeout=20000)
    # Bypass Leaflet. Satt eldSelectedBldg direkt.
    p.evaluate('''() => {
        var arr = (eldData.byggnader || []).map(function(b, i) { return {b: b, i: i}; })
            .filter(function(x) { return x.b.on_property; });
        arr.sort(function(a, b) { return (b.b.area_kvm || 0) - (a.b.area_kvm || 0); });
        if (arr.length) {
            eldSelectedBldg = { _idx: arr[0].i, lat: 0, lon: 0,
                                 andamal: arr[0].b.andamal || '',
                                 area_kvm: arr[0].b.area_kvm || 0 };
        }
    }''')
    p.evaluate("() => { if (typeof eldInitCanvas === 'function') eldInitCanvas(); }")
    p.wait_for_timeout(500)
    # Placera skorstenen ostligast mojliga.
    p.evaluate('''() => {
        var best = null, steps = 40;
        for (var j = 1; j < steps; j++) for (var i = 1; i < steps; i++) {
            var xm = eldBW * i / steps, ym = eldBH * j / steps;
            if (eldPtInPoly(xm, ym) && (!best || xm > best[0])) best = [xm, ym];
        }
        if (best) {
            eldPlacement = {x: best[0], y: best[1]};
            if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
        }
    }''')
    p.evaluate("() => { eldWizStep(3); }")
    p.wait_for_timeout(1000)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        p = ctx.new_page()
        _mocka(p)
        try:
            _goto_oster(p)
            p.screenshot(path=os.path.join(UT, 'efter_steg3.png'))
            print('efter_steg3.png sparad')
            # Direkt till step 4 (fasad) om mojligt; annars fallback.
            p.evaluate("() => { eldWizStep(4); }")
            p.wait_for_timeout(2500)
            p.screenshot(path=os.path.join(UT, 'efter_steg4.png'))
            print('efter_steg4.png sparad')
        finally:
            br.close()


if __name__ == '__main__':
    main()
