#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 363 FM: skarmbilder for iPhone 390x844 och dator 1280x900.
Eldstaden placeras med kanten 0,66 m fran vastra vaggen pa vast-lage
och i mitten pa mitt-lage.'''
import os
import time

from playwright.sync_api import sync_playwright

_UT = os.path.dirname(os.path.abspath(__file__))
_BAS = 'http://127.0.0.1:8000'


def _till_steg2(page):
    page.goto(_BAS, wait_until='domcontentloaded', timeout=60000)
    try:
        page.wait_for_load_state('networkidle', timeout=10000)
    except Exception:
        pass
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', timeout=30000)
    with page.expect_response(
            lambda r: '/api/actions/kommunkrav/0160' in r.url, timeout=30000):
        page.select_option('#eld-kommun', 'T\u00e4by')
    page.fill('#eld-trakt', 'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok')"
        ".classList.contains('hidden')", timeout=60000)
    time.sleep(1)
    page.evaluate('''() => {
        var onProp = (eldData.byggnader || [])
            .map(function(b, i) { return {b: b, i: i}; })
            .filter(function(x) { return x.b.on_property; });
        onProp.sort(function(a, b) {
            return (b.b.area_kvm || 0) - (a.b.area_kvm || 0); });
        if (onProp.length === 0) return;
        var layers = eldMapLayers || {bldgs: []};
        var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
        _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
    }''')
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    page.wait_for_selector('#eldp2.active', timeout=30000)
    time.sleep(2)


def _valj_contura_i8(page):
    page.wait_for_selector('#eld-brand-grid .brand-card', timeout=20000)
    time.sleep(0.5)
    page.evaluate(
        'var cs=document.querySelectorAll("#eld-brand-grid .brand-card");'
        'for(var i=0;i<cs.length;i++){'
        'if(cs[i].textContent.trim().indexOf("Contura")!==-1){'
        'cs[i].click(); break; } }')
    page.wait_for_selector('#eld-mod-sel optgroup', state='attached',
                            timeout=20000)
    time.sleep(1)
    page.evaluate(
        'var s=document.getElementById("eld-mod-sel");'
        'for(var i=0;i<s.options.length;i++){'
        'if(s.options[i].text.trim()==="i8" && s.options[i].value!==""){'
        's.value=s.options[i].value;'
        's.dispatchEvent(new Event("change")); break; } }')


def _till_steg3(page):
    page.fill('#eld-montor-firma', 'Testfirma')
    for sel, val in [('#eld-montor-namn', 'Test Kontakt'),
                      ('#eld-montor-telefon', '070-000 00 00')]:
        if page.is_visible(sel):
            page.fill(sel, val)
    for sel, val in [('#eld-barande-konstruktion', 'betongbjalklag'),
                      ('#eld-forbranningsluft', 'rumsluft')]:
        if page.is_visible(sel):
            page.select_option(sel, val)
    page.evaluate('eldGoToPlacering()')
    page.wait_for_selector('#eldp3.active', timeout=30000)
    time.sleep(1)
    page.evaluate("segSet('eld-antal-van','1'); eldUpdateVaningar();")
    time.sleep(0.3)
    page.evaluate(
        '(function(v){var b=document.querySelector('
        '"#eld-rum-seg .seg-btn[data-value=\'" + v + "\']");'
        'if(b){eldRumValj(v,b);}})("Vardagsrum")')
    time.sleep(0.3)


def _placera(page, lage):
    rg = 180.0 if lage == 'vast' else 270.0
    page.evaluate('''(args) => {
        var inr = eldInnerCoords || eldLocalCoords;
        var xs=inr.map(a=>a[0]), ys=inr.map(a=>a[1]);
        var minx=Math.min.apply(null,xs), maxx=Math.max.apply(null,xs);
        var miny=Math.min.apply(null,ys), maxy=Math.max.apply(null,ys);
        var tx, ty;
        if (args.lage === 'vast') { tx = minx + 0.66 + 0.25; ty = (miny+maxy)/2; }
        else { tx = (minx+maxx)/2; ty = (miny+maxy)/2; }
        eldRiktningGrad = args.rg;
        eldRiktningManual = true;
        var snap = _eldSnapRektTillInre(tx, ty, args.rg);
        eldPlacement = {x: snap[0], y: snap[1]};
        eldZonerSvar = {};
        _eldHelaHusetVy();
        eldDrawCanvas();
        if (typeof eldZonerRender === "function") eldZonerRender();
    }''', {'lage': lage, 'rg': rg})
    time.sleep(0.6)


def _svara_ja(page):
    page.evaluate(
        '() => { _KUNDFLODE = true;'
        'if (typeof eldZonerSvar !== "undefined") {'
        'eldZonerSvar = {innervagg_finns:"ja",'
        'sidor:["framfor","vanster"], brannbar:"ja"};'
        'if (typeof eldZonerRender === "function") eldZonerRender();'
        'if (typeof eldZonerUppdateraGenKnapp === "function")'
        '  eldZonerUppdateraGenKnapp();'
        'if (typeof eldDrawCanvas === "function") eldDrawCanvas();'
        '} }')
    time.sleep(0.6)


def _kor_iphone(page, lage, namn):
    _till_steg2(page)
    _valj_contura_i8(page)
    time.sleep(1)
    _till_steg3(page)
    _placera(page, lage)
    _svara_ja(page)
    page.set_viewport_size({'width': 390, 'height': 2200})
    time.sleep(0.5)
    page.screenshot(path=os.path.join(_UT, namn), full_page=True)
    print('OK ' + namn)


def _kor_dator(page, lage, namn):
    _till_steg2(page)
    _valj_contura_i8(page)
    time.sleep(1)
    _till_steg3(page)
    _placera(page, lage)
    _svara_ja(page)
    page.screenshot(path=os.path.join(_UT, namn), full_page=True)
    print('OK ' + namn)


def main():
    iphone = {'viewport': {'width': 390, 'height': 2200},
               'device_scale_factor': 3, 'is_mobile': True,
               'has_touch': True}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        for lage, namn in (
                ('vast', 'steg3_vast_iphone.png'),
        ):
            ctx = br.new_context(**iphone)
            page = ctx.new_page()
            try:
                _kor_iphone(page, lage, namn)
            finally:
                ctx.close()
        for lage, namn in (
                ('mitt', 'steg3_mitt_dator.png'),
        ):
            ctx = br.new_context(viewport={'width': 1280, 'height': 900})
            page = ctx.new_page()
            try:
                _kor_dator(page, lage, namn)
            finally:
                ctx.close()
        br.close()


if __name__ == '__main__':
    main()
