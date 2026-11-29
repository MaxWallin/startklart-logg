#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 335 BW2-4: iPhone/dator steg 3 for 0117 MARGRETELUND 13:4.

Driver Playwright genom webbgranssnittet. Satter pilotcookie, gar
genom steg 1-2 med e2e_prod-hjalpare, placerar eldstaden invid baksidan
eller mitt i rummet, tar skarmbilder, svarar Nej pa B och C, genererar
handlingar och plockar planritningen ur zip.
'''
import io
import json
import os
import re
import sys
import time
import urllib.request
import zipfile

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
import e2e_prod
from pw_prod import satt_pilotcookie

_BAS = 'https://startklart.ai'

_PLACERA_INVID_JS = r'''
(() => {
  const ic = window.eldInnerCoords;
  if (!ic || ic.length < 3) return null;
  const D = (typeof ELD_D_M !== 'undefined') ? ELD_D_M : 0.5;
  let sumX=0, sumY=0;
  for (const [x,y] of ic) { sumX+=x; sumY+=y; }
  const cX = sumX/ic.length, cY = sumY/ic.length;
  let bestI = 0, bestLen = 0;
  const n = ic.length;
  for (let i = 0; i < n; i++) {
    const [ax,ay] = ic[i], [bx,by] = ic[(i+1)%n];
    const dx = bx-ax, dy = by-ay;
    const L = Math.hypot(dx,dy);
    if (L > bestLen) { bestLen = L; bestI = i; }
  }
  const [ax,ay] = ic[bestI], [bx,by] = ic[(bestI+1)%n];
  const mx = (ax+bx)/2, my = (ay+by)/2;
  const ex = bx-ax, ey = by-ay;
  const L = Math.hypot(ex,ey);
  let nx = -ey/L, ny = ex/L;
  if (nx*(cX-mx) + ny*(cY-my) < 0) { nx = -nx; ny = -ny; }
  const cx = mx + nx*D/2;
  const cy = my + ny*D/2;
  const r = Math.atan2(-ny, -nx);
  const rg = (r * 180/Math.PI + 360) % 360;
  window.eldPlacement = {x: cx, y: cy};
  window.eldRiktningGrad = rg;
  window.eldRiktningManual = true;
  window.eldZonerSvar = {};
  if (typeof _eldMobil === 'function' && _eldMobil() && typeof _eldZoomVid === 'function') {
    _eldZoomVid(cx, cy);
  }
  if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
  if (typeof eldZonerRender === 'function') eldZonerRender();
  if (typeof _eldUppdateraNaraVagg === 'function') _eldUppdateraNaraVagg();
  return {cx, cy, rg, len: bestLen};
})()
'''

_PLACERA_MITT_JS = r'''
(() => {
  const ic = window.eldInnerCoords;
  if (!ic || ic.length < 3) return null;
  let sumX=0, sumY=0;
  for (const [x,y] of ic) { sumX+=x; sumY+=y; }
  const cx = sumX/ic.length, cy = sumY/ic.length;
  window.eldPlacement = {x: cx, y: cy};
  window.eldRiktningGrad = null;
  window.eldRiktningManual = false;
  window.eldZonerSvar = {};
  if (typeof _eldMobil === 'function' && _eldMobil() && typeof _eldZoomVid === 'function') {
    _eldZoomVid(cx, cy);
  }
  if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
  if (typeof eldZonerRender === 'function') eldZonerRender();
  if (typeof _eldUppdateraNaraVagg === 'function') _eldUppdateraNaraVagg();
  return {cx, cy};
})()
'''

_RAKNA_FRAGOR_JS = r'''
(() => {
  const zqs = document.querySelectorAll('#eld-zoner-fragor .zq[data-zon]');
  const kand = {}, fraga = {};
  const kort = {};
  zqs.forEach(z => {
    const k = z.dataset.zon;
    const txt = (z.innerText||'').replace(/\s+/g,' ').trim();
    if (z.classList.contains('kand')) {
      kand[k] = true;
      kort[k] = txt;
    } else {
      fraga[k] = txt;
    }
  });
  return {kand, fraga, kort};
})()
'''


def _driva_steg2(page, viewport):
    page.goto(_BAS, wait_until='domcontentloaded')
    satt_pilotcookie(page, _BAS)
    page.goto(_BAS, wait_until='domcontentloaded')
    page.evaluate('startEldstad()')
    e2e_prod._wait(page, '#eldp1')
    e2e_prod._valj_kommun(page, '0117')
    page.fill('#eld-trakt', 'MARGRETELUND')
    page.fill('#eld-block', '13')
    page.fill('#eld-enhet', '4')
    page.click('#eld-btn-sok')
    e2e_prod._wait(page, '#eldp2', timeout=60000)
    time.sleep(2)
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    e2e_prod._valj_contura_i8(page)
    time.sleep(1)
    page.click('[name="rokkanal"][value="invandig"]')
    time.sleep(0.3)
    page.evaluate(r"""(function() {
        var btns = document.querySelectorAll('#eld-rokror-seg .seg-btn');
        for (var i = 0; i < btns.length; i++) {
            if (btns[i].dataset.value === '150') { btns[i].click(); return; }
        }
        if (btns.length > 0) btns[0].click();
    })()""")
    time.sleep(0.3)
    page.fill('#eld-montor-firma', e2e_prod._FIRMA)
    e2e_prod._if_syn_fill(page, '#eld-montor-namn', e2e_prod._MONTOR_NAMN)
    e2e_prod._if_syn_fill(page, '#eld-montor-telefon', e2e_prod._MONTOR_TEL)
    e2e_prod._if_syn_fill(page, '#eld-montor-epost', e2e_prod._MONTOR_EPOST)
    e2e_prod._valj_select_om_syns(page, 'eld-barande-konstruktion',
                                   'betongplatta')
    e2e_prod._valj_select_om_syns(page, 'eld-forbranningsluft', 'rumsluft')
    time.sleep(0.3)
    page.evaluate('eldGoToPlacering()')
    page.wait_for_selector('#eldp3', state='visible', timeout=30000)
    time.sleep(1)


def _finish_fasad_och_hamta_zip(page):
    page.evaluate('eldStep3Next()')
    fasad = e2e_prod._vanta_fasad_eller_resultat(page, timeout=20000)
    if fasad:
        e2e_prod._fyll_fasad_steg4(
            page, takform='sadeltak', vagghojd='2,7', taklutning='27',
            skorsten_over_nock='1,0')
    page.wait_for_selector('.doc-item', timeout=180000)
    time.sleep(3)
    zip_href = page.evaluate(
        '(function(){var a=document.getElementById("eld-zip-link");'
        'return a?a.getAttribute("href"):null;})()')
    cookies = page.context.cookies(_BAS)
    cookie_hdr = '; '.join(
        '%s=%s' % (c['name'], c['value']) for c in cookies)
    full = _BAS + zip_href if zip_href and zip_href.startswith('/') else zip_href
    req = urllib.request.Request(full, headers={'Cookie': cookie_hdr})
    with urllib.request.urlopen(req) as r:
        data = r.read()
    return full, data


def _skriv_png_ur_pdf(pdf_bytes, out_png, zoom=2.0):
    import pymupdf
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    page = doc.load_page(0)
    mat = pymupdf.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat)
    pix.save(out_png)
    doc.close()


def _las_pdf_text(pdf_bytes):
    import pymupdf
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    out = []
    for i in range(doc.page_count):
        out.append(doc.load_page(i).get_text())
    doc.close()
    return '\n'.join(out)


def scenario_iphone_invid():
    print('=== BW2 iPhone invid yttervagg ===')
    with sync_playwright() as pw:
        br = pw.chromium.launch(
            headless=True, channel='chrome', args=['--no-proxy-server'])
        try:
            ctx = br.new_context(viewport={'width': 390, 'height': 844})
            page = ctx.new_page()
            _driva_steg2(page, (390, 844))
            e2e_prod._klicka_canvas(page)
            time.sleep(0.5)
            info = page.evaluate(_PLACERA_INVID_JS)
            print('placera invid info:', info)
            time.sleep(0.6)
            zoom_syns = page.evaluate(
                '(function(){var b=document.getElementById("eld-zoom-ut");'
                'return !!b && !b.classList.contains("hidden") '
                '&& b.offsetParent !== null;})()')
            print('eld-zoom-ut syns:', zoom_syns)
            page.screenshot(
                path=os.path.join(HAR, 'iphone_zoom_invid.png'),
                full_page=True)
            r1 = page.evaluate(_RAKNA_FRAGOR_JS)
            print('fragor zoom:', json.dumps(r1, ensure_ascii=False))
            # Klick "Visa hela huset"
            page.evaluate('eldAterstallVy()')
            time.sleep(0.5)
            zoom_syns2 = page.evaluate(
                '(function(){var b=document.getElementById("eld-zoom-ut");'
                'return !!b && !b.classList.contains("hidden") '
                '&& b.offsetParent !== null;})()')
            print('eld-zoom-ut efter hela:', zoom_syns2)
            page.screenshot(
                path=os.path.join(HAR, 'iphone_hela.png'),
                full_page=True)
            # Svara Nej pa alla kvarvarande fragor
            page.evaluate(
                '(function(){'
                'document.querySelectorAll('
                '"#eld-zoner-fragor .zq:not(.kand) [data-znej]")'
                '.forEach(function(b){b.click();});})()')
            time.sleep(0.5)
            # Satt material = tra for att gen-knappen ska aktiveras
            page.evaluate(
                '(function(){var b=document.querySelector('
                '"[data-mat=\\"tra\\"]"); if(b)b.click();})()')
            time.sleep(0.5)
            r2 = page.evaluate(_RAKNA_FRAGOR_JS)
            print('fragor efter nej+material:',
                  json.dumps(r2, ensure_ascii=False))
            page.screenshot(
                path=os.path.join(HAR, 'iphone_val.png'),
                full_page=True)
            # Generera handlingar
            full, data = _finish_fasad_och_hamta_zip(page)
            print('zip hamtad:', full, len(data))
            zf = zipfile.ZipFile(io.BytesIO(data))
            print('zip filer:', zf.namelist())
            with open(os.path.join(HAR, 'paket_0117_invid.zip'), 'wb') as f:
                f.write(data)
            # Las planritningen
            plan_name = next(
                n for n in zf.namelist() if 'Planritning' in n)
            fasad_name = next(
                n for n in zf.namelist() if 'Fasadritning' in n)
            plan_pdf = zf.read(plan_name)
            fasad_pdf = zf.read(fasad_name)
            with open(os.path.join(HAR, 'planritning_0117_invid.pdf'),
                      'wb') as f:
                f.write(plan_pdf)
            with open(os.path.join(HAR, 'fasadritning_0117_invid.pdf'),
                      'wb') as f:
                f.write(fasad_pdf)
            _skriv_png_ur_pdf(
                plan_pdf,
                os.path.join(HAR, '0117_planritning_invid.png'))
            text_plan = _las_pdf_text(plan_pdf)
            text_fasad = _las_pdf_text(fasad_pdf)
            with open(os.path.join(HAR, 'planritning_0117_invid.txt'),
                      'w', encoding='utf-8') as f:
                f.write(text_plan)
            with open(os.path.join(HAR, 'fasadritning_0117_invid.txt'),
                      'w', encoding='utf-8') as f:
                f.write(text_fasad)
            print('plan har "bakom yttervagg":',
                  'bakom ytterv\u00e4gg' in text_plan)
            print('plan har "innervagg":', 'innerv\u00e4gg' in text_plan)
            m = re.search(r'bakom ytterv\u00e4gg\s+(\d+)\s*cm', text_plan)
            print('plan bakom cm:', m.group(1) if m else 'INGEN')
            print('fasad har "Skorsten \u00f6ver takbel\u00e4ggning":',
                  'Skorsten \u00f6ver takbel\u00e4ggning' in text_fasad)
        finally:
            br.close()


def scenario_dator_invid():
    print('=== BW3 dator invid yttervagg ===')
    with sync_playwright() as pw:
        br = pw.chromium.launch(
            headless=True, channel='chrome', args=['--no-proxy-server'])
        try:
            ctx = br.new_context(viewport={'width': 1280, 'height': 900})
            page = ctx.new_page()
            _driva_steg2(page, (1280, 900))
            e2e_prod._klicka_canvas(page)
            time.sleep(0.5)
            info = page.evaluate(_PLACERA_INVID_JS)
            print('placera invid info:', info)
            time.sleep(0.5)
            zoom_syns = page.evaluate(
                '(function(){var b=document.getElementById("eld-zoom-ut");'
                'return !!b && !b.classList.contains("hidden") '
                '&& b.offsetParent !== null;})()')
            print('eld-zoom-ut syns (dator):', zoom_syns)
            r = page.evaluate(_RAKNA_FRAGOR_JS)
            print('fragor dator invid:', json.dumps(r, ensure_ascii=False))
            page.screenshot(
                path=os.path.join(HAR, 'dator_invid.png'),
                full_page=True)
        finally:
            br.close()


def scenario_iphone_mitt():
    print('=== BW4 iPhone mitt i rummet ===')
    with sync_playwright() as pw:
        br = pw.chromium.launch(
            headless=True, channel='chrome', args=['--no-proxy-server'])
        try:
            ctx = br.new_context(viewport={'width': 390, 'height': 844})
            page = ctx.new_page()
            _driva_steg2(page, (390, 844))
            e2e_prod._klicka_canvas(page)
            time.sleep(0.5)
            info = page.evaluate(_PLACERA_MITT_JS)
            print('placera mitt info:', info)
            time.sleep(0.5)
            r = page.evaluate(_RAKNA_FRAGOR_JS)
            print('fragor iphone mitt:', json.dumps(r, ensure_ascii=False))
            page.screenshot(
                path=os.path.join(HAR, 'iphone_mitt.png'),
                full_page=True)
        finally:
            br.close()


if __name__ == '__main__':
    val = sys.argv[1] if len(sys.argv) > 1 else 'alla'
    if val in ('iphone_invid', 'alla'):
        scenario_iphone_invid()
    if val in ('dator_invid', 'alla'):
        scenario_dator_invid()
    if val in ('iphone_mitt', 'alla'):
        scenario_iphone_mitt()
