#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 362 FJ: mater overlap mellan etiketter i #eld-cv-overlay.'''
import os
import sys
import time

from playwright.sync_api import sync_playwright

_UT = os.path.dirname(os.path.abspath(__file__))
_BAS = 'http://127.0.0.1:8000'


def _till_steg3(page):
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
    page.wait_for_selector('#eld-brand-grid .brand-card', timeout=20000)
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
    page.fill('#eld-montor-firma', 'Testfirma')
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


def _placera_svara(page, lage, zoom):
    page.evaluate('''(lage) => {
        var inr = eldInnerCoords || eldLocalCoords;
        var xs=inr.map(a=>a[0]), ys=inr.map(a=>a[1]);
        var minx=Math.min.apply(null,xs), maxx=Math.max.apply(null,xs);
        var miny=Math.min.apply(null,ys), maxy=Math.max.apply(null,ys);
        var tx, ty;
        if (lage==='vast'){ tx=minx+1.6; ty=miny+0.65*(maxy-miny); }
        else { tx=(minx+maxx)/2; ty=(miny+maxy)/2; }
        var snap = eldSnapTillInre(tx, ty);
        eldPlacement = {x: snap[0], y: snap[1]};
        eldZonerSvar = {};
        _eldHelaHusetVy();
        eldDrawCanvas();
        if (typeof eldZonerRender === 'function') eldZonerRender();
    }''', lage)
    time.sleep(0.4)
    page.evaluate(
        '() => { _KUNDFLODE = true;'
        'if (typeof eldZonerSvar !== "undefined") {'
        'eldZonerSvar = {innervagg_finns:"ja",'
        'sidor:["framfor","vanster"], brannbar:"ja"};'
        'if (typeof eldZonerRender === "function") eldZonerRender();'
        'if (typeof eldDrawCanvas === "function") eldDrawCanvas();'
        '} }')
    time.sleep(0.3)
    if zoom:
        page.evaluate('''() => {
            if (eldPlacement) _eldZoomVid(eldPlacement.x, eldPlacement.y);
            if (typeof eldDrawCanvas === "function") eldDrawCanvas();
        }''')
        time.sleep(0.4)


def _mat_bboxar(page):
    return page.evaluate('''() => {
        var out = [];
        var sel = '#eld-overlay .eld-pil-label, '
                  + '#eld-overlay .eld-innerv-label, '
                  + '#eld-overlay .eld-zbl';
        document.querySelectorAll(sel).forEach(function(el){
            var r = el.getBoundingClientRect();
            if (r.width < 1 || r.height < 1) return;
            var vis = (window.getComputedStyle(el).visibility !== 'hidden'
                       && window.getComputedStyle(el).display !== 'none');
            if (!vis) return;
            out.push({cls: el.className,
                      txt: (el.textContent || '').trim(),
                      x: r.left, y: r.top, w: r.width, h: r.height});
        });
        return out;
    }''')


def _overlap(a, b):
    ax1 = a['x'] + a['w']; ay1 = a['y'] + a['h']
    bx1 = b['x'] + b['w']; by1 = b['y'] + b['h']
    return not (ax1 <= b['x'] or bx1 <= a['x']
                or ay1 <= b['y'] or by1 <= a['y'])


def _kor_fall(page, lage, zoom, viewport):
    page.set_viewport_size(viewport)
    time.sleep(0.3)
    _till_steg3(page)
    _placera_svara(page, lage, zoom)
    time.sleep(0.3)
    bbs = _mat_bboxar(page)
    nvis = ', '.join('%s=%s' % (b['cls'].split(' ')[0], b['txt']) for b in bbs)
    print('  etiketter:', nvis)
    hitt = 0
    for i, a in enumerate(bbs):
        for b in bbs[i + 1:]:
            if _overlap(a, b):
                print('  OVERLAP:', a['cls'], a['txt'], 'vs',
                      b['cls'], b['txt'])
                hitt += 1
    print('  overlaps:', hitt)
    return hitt


def main():
    iphone = {'viewport': {'width': 390, 'height': 844},
               'device_scale_factor': 3, 'is_mobile': True,
               'has_touch': True}
    fall = [
        ('vast', False, {'width': 390, 'height': 844}, 'iphone-oinzoomat'),
        ('vast', True, {'width': 390, 'height': 844}, 'iphone-zoomat'),
        ('mitt', False, {'width': 390, 'height': 844}, 'iphone-oinzoomat'),
        ('mitt', False, {'width': 1280, 'height': 900}, 'dator'),
    ]
    totsum = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        for lage, zoom, vp, namn in fall:
            desktop = (vp.get('width', 0) > 767)
            ctx_opts = {'viewport': vp}
            if not desktop:
                ctx_opts.update({'device_scale_factor': 3,
                                  'is_mobile': True, 'has_touch': True})
            ctx = br.new_context(**ctx_opts)
            page = ctx.new_page()
            try:
                print('== %s %s zoom=%s ==' % (namn, lage, zoom))
                totsum += _kor_fall(page, lage, zoom, vp)
            finally:
                ctx.close()
        br.close()
    print('TOTALT OVERLAPS:', totsum)
    sys.exit(0 if totsum == 0 else 1)


if __name__ == '__main__':
    main()
