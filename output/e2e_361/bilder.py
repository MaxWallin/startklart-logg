#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 361: skarmbilder efter rattningar for (a)-(d).
Mot localhost:8000. Enbart 0160 LAHALL 12:9 med Framfor + Vanster + brannbar Ja.
'''
import io
import os
import re
import sys
import time
import zipfile

from playwright.sync_api import sync_playwright

ROT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
UT = os.path.dirname(os.path.abspath(__file__))
BAS = 'http://127.0.0.1:8000'
sys.path.insert(0, ROT)


def _till_steg2(page):
    page.goto(BAS, wait_until='domcontentloaded', timeout=60000)
    try:
        page.wait_for_load_state('networkidle', timeout=10000)
    except Exception:
        pass
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', timeout=30000)
    with page.expect_response(
            lambda r: '/api/actions/kommunkrav/0160' in r.url,
            timeout=30000):
        page.select_option('#eld-kommun', 'T\u00e4by')
    page.fill('#eld-trakt', 'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok')"
        ".classList.contains('hidden')",
        timeout=60000)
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
        'var cs = document.querySelectorAll("#eld-brand-grid .brand-card");'
        'for (var i=0; i<cs.length; i++){'
        'if (cs[i].textContent.trim().indexOf("Contura")!==-1){'
        'cs[i].click(); break; } }'
    )
    page.wait_for_selector('#eld-mod-sel optgroup', state='attached',
                            timeout=20000)
    time.sleep(1)
    page.evaluate(
        'var s=document.getElementById("eld-mod-sel");'
        'for (var i=0;i<s.options.length;i++){'
        'if (s.options[i].text.trim()==="i8" && s.options[i].value!==""){'
        's.value=s.options[i].value;'
        's.dispatchEvent(new Event("change")); break; } }'
    )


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
        'if(b){eldRumValj(v,b);}})("Vardagsrum")'
    )
    time.sleep(0.3)


def _placera_nara_vastra(page):
    page.evaluate('''() => {
        var inr = eldInnerCoords || eldLocalCoords;
        var xs = inr.map(a=>a[0]), ys = inr.map(a=>a[1]);
        var minx = Math.min.apply(null, xs);
        var maxx = Math.max.apply(null, xs);
        var miny = Math.min.apply(null, ys);
        var maxy = Math.max.apply(null, ys);
        var tx = minx + 1.6;
        var ty = miny + 0.65 * (maxy - miny);
        var snap = eldSnapTillInre(tx, ty);
        eldPlacement = {x: snap[0], y: snap[1]};
        eldZonerSvar = {};
        if (typeof _eldZoomVid === "function") _eldZoomVid(snap[0], snap[1]);
        eldDrawCanvas();
        if (typeof eldZonerRender === "function") eldZonerRender();
    }''')
    time.sleep(0.6)
    placed = page.evaluate(
        '() => eldPlacement ? {x: eldPlacement.x, y: eldPlacement.y} : null')
    print('placerad=' + str(placed))


def _svara_ja_framfor_vanster(page):
    page.evaluate(
        '() => { _KUNDFLODE = true;'
        'if (typeof eldZonerSvar !== "undefined") {'
        'eldZonerSvar = {innervagg_finns:"ja",'
        'sidor:["framfor","vanster"], brannbar:"ja"};'
        'if (typeof eldZonerRender === "function") eldZonerRender();'
        'if (typeof eldZonerUppdateraGenKnapp === "function")'
        '  eldZonerUppdateraGenKnapp();'
        'if (typeof eldDrawCanvas === "function") eldDrawCanvas();'
        '} }'
    )
    time.sleep(0.6)


def _skarma_iphone(page, namn):
    page.set_viewport_size({'width': 390, 'height': 2200})
    time.sleep(0.5)
    page.screenshot(path=os.path.join(UT, namn), full_page=True)
    print('OK ' + namn)
    page.set_viewport_size({'width': 1280, 'height': 900})


def _hamta_planritning(page, namn_pdf, namn_mitt):
    with page.expect_response(
            lambda r: '/api/generate/eldstad' in r.url, timeout=180000) as rinfo:
        page.evaluate('eldStep3Next()')
    resp = rinfo.value
    print('status=%s bytes=%s' % (resp.status, len(resp.body())))
    if resp.status != 200:
        print('fel body: ' + resp.body()[:800].decode(errors='replace'))
        return False
    data = resp.body()
    try:
        import json as _json
        meta = _json.loads(data.decode('utf-8'))
    except Exception:
        print('oknt svar; sparar')
        with open(os.path.join(UT, namn_pdf + '.bin'), 'wb') as g:
            g.write(data)
        return False
    run_id = meta.get('run_id', '')
    r = page.request.get(BAS + '/files/' + run_id + '/planritning_inomhus.pdf')
    with open(os.path.join(UT, namn_pdf), 'wb') as g:
        g.write(r.body())
    rp = page.request.get(BAS + '/files/' + run_id + '/planritning_inomhus.png')
    with open(os.path.join(UT, namn_mitt), 'wb') as g:
        g.write(rp.body())
    print('OK ' + namn_pdf + ' ' + namn_mitt)
    return True


def kor(page, placera_mitt=False, skarm_namn='steg3_ja_iphone.png'):
    _till_steg2(page)
    _valj_contura_i8(page)
    time.sleep(1)
    _till_steg3(page)
    if placera_mitt:
        page.evaluate('''() => {
            var xs = eldInnerCoords.map(a=>a[0]);
            var ys = eldInnerCoords.map(a=>a[1]);
            var cx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2;
            var cy = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
            var snap = eldSnapTillInre(cx, cy);
            eldPlacement = {x: snap[0], y: snap[1]};
            eldZonerSvar = {};
            if (typeof _eldZoomVid === "function")
                _eldZoomVid(snap[0], snap[1]);
            eldDrawCanvas();
            if (typeof eldZonerRender === "function") eldZonerRender();
        }''')
        time.sleep(0.6)
    else:
        _placera_nara_vastra(page)
    _svara_ja_framfor_vanster(page)
    _skarma_iphone(page, skarm_namn)


def _hamta_poly(page, kommunnamn, trakt, nummer):
    page.goto(BAS, wait_until='domcontentloaded', timeout=60000)
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', timeout=30000)
    with page.expect_response(
            lambda r: '/api/actions/kommunkrav/' in r.url, timeout=30000):
        page.select_option('#eld-kommun', kommunnamn)
    page.fill('#eld-trakt', trakt)
    page.fill('#eld-nummer', nummer)
    with page.expect_response(
            lambda r: '/fastighet/search' in r.url, timeout=60000) as rinfo:
        page.click('#eld-btn-sok')
    data = rinfo.value.json()
    byggnader = data.get('byggnader') or []
    on_prop = [b for b in byggnader if b.get('on_property')]
    on_prop.sort(key=lambda b: -(b.get('area_kvm') or 0))
    return on_prop[0]['coords']


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome')
        iphone = {'viewport': {'width': 390, 'height': 2200},
                   'device_scale_factor': 3, 'is_mobile': True,
                   'has_touch': True}
        ctx = br.new_context(**iphone)
        page = ctx.new_page()
        try:
            kor(page, placera_mitt=False, skarm_namn='steg3_ja_iphone.png')
        finally:
            ctx.close()
        ctx = br.new_context(**iphone)
        page = ctx.new_page()
        try:
            kor(page, placera_mitt=True, skarm_namn='steg3_mitt_iphone.png')
        finally:
            ctx.close()
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        page = ctx.new_page()
        try:
            lahall_coords = _hamta_poly(page, 'T\u00e4by', 'LAH\u00c4LL', '12:9')
            margretelund_coords = _hamta_poly(
                page, '\u00d6ster\u00e5ker', 'MARGRETELUND', '13:4')
        finally:
            ctx.close()
            br.close()

    import json
    with open(os.path.join(UT, 'poly.json'), 'w') as f:
        json.dump({'0160': lahall_coords, '0117': margretelund_coords}, f)
    _generera_pdf_bilder()


def _generera_pdf_bilder():
    import json
    from startklart.generators.planritning_inomhus import (
        generate_planritning_inomhus_pdf,
    )
    from shapely.geometry import Polygon
    from pyproj import Transformer

    with open(os.path.join(UT, 'poly.json')) as f:
        data = json.load(f)

    tr = Transformer.from_crs('EPSG:4326', 'EPSG:3006', always_xy=True)
    for kod, params in (
            ('0160', ('Vardagsrum', (0.9, 'mid'))),
            ('0117', ('Vardagsrum', (0.9, 'mid'))),
    ):
        coords_wgs = data[kod]
        coords_m = [tr.transform(lon, lat) for lat, lon in coords_wgs]
        poly = Polygon(coords_m)
        minx, miny, maxx, maxy = poly.bounds
        rum, (dx, _) = params
        pos = (minx + dx, (miny + maxy) / 2)
        _gen(poly, pos, kod, rum, 'planritning_%s.pdf' % kod,
             'planritning_%s.png' % kod)
        pos_mitt = ((minx + maxx) / 2, (miny + maxy) / 2)
        _gen(poly, pos_mitt, kod, rum, 'planritning_%s_mitt.pdf' % kod,
             'planritning_%s_mitt.png' % kod)


def _gen(poly, pos, kod, rumsnamn, pdfnamn, pngnamn):
    from startklart.generators.planritning_inomhus import (
        generate_planritning_inomhus, generate_planritning_inomhus_pdf,
    )
    from shapely.geometry import Polygon
    minx, miny, _, _ = poly.bounds
    local_poly = Polygon([(x - minx, y - miny) for x, y in poly.exterior.coords])
    local_pos = (pos[0] - minx, pos[1] - miny)
    vgs = {'innervagg_finns': 'ja', 'sidor': ['framfor', 'vanster'],
           'brannbar': 'ja', 'ytterv_material': ''}
    pdfp = os.path.join(UT, pdfnamn)
    pngp = os.path.join(UT, pngnamn)
    generate_planritning_inomhus_pdf(
        local_poly, object_pos_m=local_pos, trakt=kod, block='-', enhet='-',
        output_path=pdfp, rumsnamn=rumsnamn, vaggsvar=vgs)
    generate_planritning_inomhus(
        local_poly, object_pos_m=local_pos, trakt=kod, block='-', enhet='-',
        output_path=pngp, rumsnamn=rumsnamn, vaggsvar=vgs)
    print('OK %s %s' % (pdfnamn, pngnamn))


if __name__ == '__main__':
    main()
