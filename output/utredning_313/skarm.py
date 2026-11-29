# -*- coding: utf-8 -*-
# Tar skarmbilder av dagens planritningssteg i steg 3 fran eldstadsflodet.
# Gar genom guiden med MARGRETELUND 13:4 (0117), valjer eldstad-byggnad,
# fyller steg 1 och 2 sa att steg 3 (placering + rum) visas, och sparar
# PNG dator + iPhone-storlek. Enbart lokal server, ingen produktion.

import os
import sys
import time

from playwright.sync_api import sync_playwright

UT = os.path.dirname(os.path.abspath(__file__))
URL = 'http://localhost:8000/'


def _skarm(sida, path):
    sida.screenshot(path=path, full_page=True)
    print('Skrev', path, os.path.getsize(path), 'byte')


def _gang_igenom(sida):
    sida.wait_for_selector('#eld-canvas', timeout=10000, state='attached')
    sida.evaluate(
        "document.querySelectorAll('.view').forEach(e=>e.classList.add('hidden'));"
        "var v=document.getElementById('view-eldstad');"
        "if(v){v.classList.remove('hidden');}"
        "document.querySelectorAll('#view-eldstad .wiz-panel').forEach(e=>"
        "{e.classList.remove('active');e.style.display='none';});"
        "var p=document.getElementById('eldp3');"
        "if(p){p.classList.add('active');p.style.display='';}"
    )
    time.sleep(0.5)


def kor():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', headless=True)
        for namn, w, h in (('dator', 1366, 900), ('iphone', 390, 844)):
            kontext = browser.new_context(viewport={'width': w, 'height': h})
            sida = kontext.new_page()
            try:
                sida.goto(URL, timeout=12000)
                _gang_igenom(sida)
            except Exception as e:
                print('Fel vid navigering', namn, repr(e))
            path = os.path.join(UT, 'steg3_%s.png' % namn)
            try:
                _skarm(sida, path)
            except Exception as e:
                print('Fel vid skarm', namn, repr(e))
            kontext.close()
        browser.close()


if __name__ == '__main__':
    kor()
