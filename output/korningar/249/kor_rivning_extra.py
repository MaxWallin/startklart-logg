#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 249 PI-extra: rivning 0117 och 0162 via produktionens UI.'''
import json
import os
import sys
import time
import urllib.parse

import requests
from playwright.sync_api import sync_playwright

BAS = 'https://startklart.ai'
ROT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
UT = os.path.join(ROT, 'output', 'e2e_prod_249', 'extra')
os.makedirs(UT, exist_ok=True)


def _klicka_byggnad(page):
    cvs = page.query_selector('#rv-map')
    box = cvs.bounding_box()
    page.mouse.click(box['x'] + box['width'] / 2,
                     box['y'] + box['height'] / 2)
    time.sleep(0.6)


def kor(kommun_label, trakt, block, enhet, kod, variant):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1280, 'height': 1200})
        page = ctx.new_page()
        page.goto(BAS + '/', wait_until='domcontentloaded')
        page.wait_for_selector('#pilot-grid .pilot-card', state='visible',
                               timeout=30000)
        page.click('[data-pilot-id="rivning"]')
        page.wait_for_selector('#view-rivning', state='visible')
        page.select_option('#rv-kommun', label=kommun_label)
        page.fill('#rv-trakt', trakt)
        page.fill('#rv-block', block or '')
        page.fill('#rv-enhet', enhet)
        page.click('#btn-sok')
        page.wait_for_selector('#wp2.wiz-panel.active', timeout=30000)
        time.sleep(2.0)
        _klicka_byggnad(page)
        time.sleep(0.5)
        page.evaluate('wizStep(3)')
        page.wait_for_selector('#wp3.wiz-panel.active', timeout=5000)
        if variant == 'anmalan':
            page.evaluate(
                "var p=document.getElementById('rv-plan');"
                "p.checked=false; if(p.onchange)p.onchange();")
            time.sleep(0.3)
        page.wait_for_selector('#btn-rv-next:not([style*="display: none"])',
                               timeout=5000)
        page.click('#btn-rv-next')
        page.wait_for_selector('#wpm.wiz-panel.active', timeout=5000)
        time.sleep(0.3)
        page.evaluate(
            "(function(){var kat=RV_MAT_KATEGORIER;"
            "for(var i=0;i<kat.length;i++){"
            "var r=document.querySelector("
            "'input[name=\"mat-'+kat[i][0]+'\"][value=\"Nej\"]');"
            "if(r){r.checked=true;r.dispatchEvent(new Event('change'));}}})()")
        time.sleep(0.3)
        page.click('#btn-mat-next')
        page.wait_for_selector('#wp4.wiz-panel.active', timeout=5000)
        time.sleep(0.4)
        page.wait_for_selector('#btn-gen:not([style*="display: none"])',
                               timeout=5000)
        page.click('#btn-gen')
        page.wait_for_selector('#wp5.wiz-panel.active', timeout=10000)
        page.wait_for_function(
            "() => { var l = document.getElementById('rv-zip-link');"
            " return l && !l.classList.contains('hidden'); }",
            timeout=120000)
        time.sleep(1.0)
        png = os.path.join(UT, 'sista_sidan_%s_%s.png' % (kod, variant))
        page.screenshot(path=png, full_page=True)
        zip_rel = page.evaluate(
            "(function(){var a=document.getElementById('rv-zip-link');"
            "return a?a.getAttribute('href'):null;})()")
        info = page.evaluate(
            "(function(){var a=document.getElementById('rv-zip-info');"
            "return a?a.textContent:null;})()")
        guide_item = page.evaluate(
            "(function(){var i=document.getElementById('rv-guide-item');"
            "return i?i.textContent:null;})()")
        br.close()

    lokal = os.path.join(UT, 'rivning_%s_%s.zip' % (kod, variant))
    if zip_rel:
        full = zip_rel if zip_rel.startswith('http') else BAS + zip_rel
        safe = urllib.parse.quote(full, safe=':/?&=%')
        r = requests.get(safe, timeout=300)
        r.raise_for_status()
        with open(lokal, 'wb') as f:
            f.write(r.content)
    return {'kod': kod, 'variant': variant,
            'zip': zip_rel, 'info': info,
            'guide_item': guide_item, 'lokal': lokal}


def main():
    resultat = []
    resultat.append(kor('\u00d6ster\u00e5ker', 'MARGRETELUND',
                        '13', '4', '0117', 'lov'))
    resultat.append(kor('Danderyd', 'MENJA', '', '6',
                        '0162', 'anmalan'))
    with open(os.path.join(UT, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print(json.dumps(resultat, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
