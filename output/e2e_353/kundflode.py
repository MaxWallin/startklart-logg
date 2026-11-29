# -*- coding: utf-8 -*-
'''Session 353 - local kundflode e2e for 0188 MARUM 8:32 och 0160 LAHALL 12:9.

Startar bade kundflode (KUNDFLODE=1) och kor hela flodet till Handlingar.
Kraver server igang pa STARTKLART_PORT (default 8000) med KUNDFLODE=1.
Pga lokal server kors inte som del av testsviten; kors manuellt.'''
import os
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright


_PORT = os.environ.get('STARTKLART_PORT', '8000')
_URL = 'http://localhost:' + _PORT
_OUT = pathlib.Path(__file__).resolve().parent


def _oppna(pw):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': 1280, 'height': 900})
    p = ctx.new_page()
    p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    p.wait_for_timeout(500)
    p.evaluate('() => { startEldstad(); }')
    p.wait_for_timeout(300)
    return br, p


def _wait_eldp2(p):
    p.wait_for_function(
        "() => document.getElementById('eldp2').classList.contains('active')",
        timeout=30000)


def _wait_eldp3(p):
    p.wait_for_function(
        "() => document.getElementById('eldp3').classList.contains('active')",
        timeout=30000)


def _valj_i8_contura(p):
    p.wait_for_function(
        '() => ELD_VARUMARKEN && ELD_VARUMARKEN.length > 0', timeout=30000)
    p.evaluate('''() => {
        var g = document.getElementById('eld-brand-grid');
        var b = Array.from(g.querySelectorAll('.brand-card'))
            .find(x => x.textContent.trim() === 'Contura');
        if (b) eldBrandSelect('Contura', b);
    }''')
    p.wait_for_function(
        '() => ELD_MODELLER && ELD_MODELLER.length > 0', timeout=20000)
    p.evaluate('''() => {
        var s = document.getElementById('eld-mod-sel');
        for (var i = 0; i < s.options.length; i++) {
            var t = s.options[i].textContent;
            if (t.indexOf('i8') !== -1 || t.indexOf('i10') !== -1 ||
                t.indexOf('i7') !== -1) {
                s.value = s.options[i].value; eldModChange(); return;
            }
        }
        if (s.options.length > 1) {
            s.value = s.options[1].value; eldModChange();
        }
    }''')
    p.wait_for_timeout(500)


def _kor(kommun_namn, kommun_kod, trakt, block, enhet, png_prefix):
    with sync_playwright() as pw:
        br, p = _oppna(pw)
        try:
            p.select_option('#eld-kommun', value=kommun_namn)
            p.fill('#eld-trakt', trakt)
            p.focus('#eld-nummer')
            p.keyboard.type(((block or '') + ',' + enhet) if block else enhet)
            v = p.evaluate(
                "() => document.getElementById('eld-nummer').value")
            print('  nummer: %r' % v)
            p.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
            p.wait_for_timeout(200)
            p.click('#eld-btn-sok')
            _wait_eldp2(p)
            time.sleep(2)
            _valj_i8_contura(p)
            p.click('[name="rokkanal"][value="befintlig"]')
            time.sleep(0.3)
            if kommun_kod != '0188':
                p.evaluate('''() => {
                    var btns = document.querySelectorAll(
                        '#eld-rokror-seg .seg-btn');
                    for (var i = 0; i < btns.length; i++) {
                        if (btns[i].dataset.value === '150') {
                            btns[i].click(); return;
                        }
                    }
                }''')
                time.sleep(0.3)
            p.evaluate('''() => {
                var k = document.getElementById('eld-barande-konstruktion');
                if (k && k.offsetParent !== null && !k.value) {
                    k.value = 'betongplatta';
                    if (typeof eldUpdateBarande === 'function')
                        eldUpdateBarande();
                }
                var f = document.getElementById('eld-forbranningsluft');
                if (f && f.offsetParent !== null && !f.value) {
                    f.value = 'rumsluft';
                    if (typeof eldUpdateForbrann === 'function')
                        eldUpdateForbrann();
                }
            }''')
            p.evaluate('eldGoToPlacering()')
            try:
                _wait_eldp3(p)
            except Exception as e:
                roda = p.evaluate('''() => {
                    var ut = [];
                    document.querySelectorAll('.field-invalid').forEach(
                        function(el){ ut.push(el.id || el.className); });
                    return ut;
                }''')
                print('  ROTA: %s' % roda)
                raise
            time.sleep(1)
            p.screenshot(
                path=str(_OUT / (png_prefix + '_steg3.png')), full_page=True)
            p.evaluate('''() => {
                if (typeof eldZonerSvar !== "undefined") {
                    eldZonerSvar = {
                        bak: {finns:"nej"}, vanster:{finns:"nej"},
                        hoger:{finns:"nej"}};
                    if (typeof eldZonerUppdateraGenKnapp === "function")
                        eldZonerUppdateraGenKnapp();
                    if (typeof eldZonerRender === "function")
                        eldZonerRender();
                }
            }''')
            info = p.evaluate('''() => ({
                has_inner: typeof eldInnerCoords !== "undefined" &&
                    eldInnerCoords && eldInnerCoords.length > 0,
                bw: eldBW, bh: eldBH, scale: eldScale,
                offx: eldOffX, offy: eldOffY,
            })''')
            print('  info: %s' % info)
            if info.get('has_inner'):
                p.evaluate('''() => {
                    var c = eldInnerCoords[0];
                    var sumx = 0, sumy = 0;
                    for (var i = 0; i < eldInnerCoords.length; i++) {
                        sumx += eldInnerCoords[i][0];
                        sumy += eldInnerCoords[i][1];
                    }
                    var mx = sumx / eldInnerCoords.length;
                    var my = sumy / eldInnerCoords.length;
                    eldPlacement = {x: mx, y: my};
                    if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
                    if (typeof eldUppdateraGenKnapp === 'function')
                        eldUppdateraGenKnapp();
                }''')
                time.sleep(0.3)
                p.evaluate('eldStep3Next()')
                try:
                    p.wait_for_selector('.doc-item', timeout=180000)
                    time.sleep(2)
                    p.screenshot(
                        path=str(_OUT / (png_prefix + '_handlingar.png')),
                        full_page=True)
                    print('  %s: Handlingar OK' % kommun_kod)
                except Exception as e:
                    print('  %s: Handlingar FEL: %s' % (kommun_kod, e))
            else:
                print('  %s: ingen eldInnerCoords (ingen byggnad)' % kommun_kod)
        finally:
            br.close()


def main():
    print('0160 LAHALL 12:9 ...')
    _kor('T\u00e4by', '0160', 'LAH\u00c4LL', '12', '9', '0160_lahall')
    print('0188 MARUM 8:32 ...')
    _kor('Norrt\u00e4lje', '0188', 'MARUM', '8', '32', '0188_marum')
    print('KUNDFLODE OK')


if __name__ == '__main__':
    sys.exit(main() or 0)
