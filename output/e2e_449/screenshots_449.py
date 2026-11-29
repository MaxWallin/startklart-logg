#!/usr/bin/env python3
'''Session 449 Playwright-screenshots: hojdreglagen, detaljrutan, rivning.

Oppnar riktigt UI mot localhost:8000, mockar inte polygoner for rivning
(behover riktig byggnad fran /fastighet/search).
'''
import json
import os

from playwright.sync_api import sync_playwright


UT = os.path.dirname(os.path.abspath(__file__))
URL = 'http://localhost:8000'


def dator_ctx(pw):
    br = pw.chromium.launch(channel='chrome', headless=True)
    return br, br.new_context(viewport={'width': 1440, 'height': 900})


def iphone_ctx(pw):
    br = pw.chromium.launch(channel='chrome', headless=True)
    return br, br.new_context(viewport={'width': 390, 'height': 844},
                               device_scale_factor=2.0, is_mobile=True)


def skott(p, namn):
    p.screenshot(path=os.path.join(UT, namn + '.png'), full_page=True)


def sattPilotkod(p):
    kod = open('/Users/max/StartKlart/lokal_hemligt/pilotkod_e2e.txt').read().strip()
    p.evaluate('(k) => { localStorage.setItem("pilotkod_sess", k); }', kod)


def hojdreglage_dator():
    with sync_playwright() as pw:
        br, ctx = dator_ctx(pw)
        p = ctx.new_page()
        try:
            p.goto(URL, wait_until='domcontentloaded', timeout=60000)
            sattPilotkod(p)
            p.evaluate('''() => {
                if (typeof startEldstad === 'function') startEldstad();
                if (typeof eldWizStep === 'function') eldWizStep(2);
                var r = document.querySelector('input[name="rokkanal"][value="invandig"]');
                if (r) { r.checked = true; if (typeof eldUpdateRokkanal === 'function') eldUpdateRokkanal(); }
                if (typeof eldFasadStegOppnas === 'function') eldFasadStegOppnas();
                if (typeof eldFasadVisaJustera === 'function') eldFasadVisaJustera('skorsten');
            }''')
            p.wait_for_timeout(500)
            skott(p, 'reglage_ny_dator')
            p.evaluate('''() => {
                var r = document.querySelector('input[name="rokkanal"][value="befintlig"]');
                if (r) { r.checked = true; if (typeof eldUpdateRokkanal === 'function') eldUpdateRokkanal(); }
                if (typeof _eldFasadVisaBefintligFalt === 'function') _eldFasadVisaBefintligFalt();
            }''')
            p.wait_for_timeout(500)
            skott(p, 'reglage_befintlig_dator')
        finally:
            br.close()


def hojdreglage_iphone():
    with sync_playwright() as pw:
        br, ctx = iphone_ctx(pw)
        p = ctx.new_page()
        try:
            p.goto(URL, wait_until='domcontentloaded', timeout=60000)
            sattPilotkod(p)
            p.evaluate('''() => {
                if (typeof startEldstad === 'function') startEldstad();
                if (typeof eldWizStep === 'function') eldWizStep(2);
                var r = document.querySelector('input[name="rokkanal"][value="invandig"]');
                if (r) { r.checked = true; if (typeof eldUpdateRokkanal === 'function') eldUpdateRokkanal(); }
                if (typeof eldFasadStegOppnas === 'function') eldFasadStegOppnas();
                if (typeof eldFasadVisaJustera === 'function') eldFasadVisaJustera('skorsten');
            }''')
            p.wait_for_timeout(500)
            skott(p, 'reglage_ny_iphone')
            p.evaluate('''() => {
                var r = document.querySelector('input[name="rokkanal"][value="befintlig"]');
                if (r) { r.checked = true; if (typeof eldUpdateRokkanal === 'function') eldUpdateRokkanal(); }
                if (typeof _eldFasadVisaBefintligFalt === 'function') _eldFasadVisaBefintligFalt();
            }''')
            p.wait_for_timeout(500)
            skott(p, 'reglage_befintlig_iphone')
        finally:
            br.close()


def detaljruta_dator():
    with sync_playwright() as pw:
        br, ctx = dator_ctx(pw)
        p = ctx.new_page()
        try:
            p.goto(URL, wait_until='domcontentloaded', timeout=60000)
            sattPilotkod(p)
            p.evaluate('''() => {
                if (typeof startEldstad === 'function') startEldstad();
                if (typeof eldWizStep === 'function') eldWizStep(2);
                var r = document.querySelector('input[name="rokkanal"][value="invandig"]');
                if (r) { r.checked = true; if (typeof eldUpdateRokkanal === 'function') eldUpdateRokkanal(); }
                if (typeof eldFasadStegOppnas === 'function') eldFasadStegOppnas();
                if (typeof eldFasadVaxlaBransch === 'function') eldFasadVaxlaBransch();
            }''')
            p.wait_for_timeout(1200)
            skott(p, 'detaljruta_oppen')
        finally:
            br.close()


def rivning_dator():
    with sync_playwright() as pw:
        br, ctx = dator_ctx(pw)
        p = ctx.new_page()
        try:
            p.goto(URL, wait_until='domcontentloaded', timeout=60000)
            sattPilotkod(p)
            p.evaluate('''() => {
                if (typeof startRivning === 'function') startRivning();
                document.getElementById('rv-kommun').value = 'T\u00e4by';
                document.getElementById('rv-trakt').value = 'LAH\u00c4LL';
                document.getElementById('rv-block').value = '12';
                document.getElementById('rv-enhet').value = '9';
            }''')
            p.wait_for_timeout(300)
            p.evaluate('() => { rvSearch(); }')
            p.wait_for_timeout(6000)
            p.evaluate('''() => {
                var byggnad = (rvData && rvData.byggnader || [])
                              .find(function(b) { return b.on_property; });
                if (byggnad) {
                    var idx = rvData.byggnader.indexOf(byggnad);
                    var poly = (rvLayers.bldgs && rvLayers.bldgs[idx]) || null;
                    selectBuilding(byggnad, idx, poly);
                }
            }''')
            p.wait_for_timeout(500)
            p.evaluate('() => wizStep(3)')
            p.wait_for_timeout(500)
            skott(p, 'rivning_bedomning_dator')
        finally:
            br.close()


if __name__ == '__main__':
    print('reglage dator...')
    hojdreglage_dator()
    print('reglage iphone...')
    hojdreglage_iphone()
    print('detaljruta dator...')
    detaljruta_dator()
    print('rivning dator...')
    rivning_dator()
    print('klart')
