# -*- coding: utf-8 -*-
'''Skarmbilder for session 670: fasadval per rokkanal.

Tar bilder vid steg 2 med rokkanalval for en upload-kommun (0115) och
en utan-fasad-kommun (2321). Bredd 390, lokal server.
'''
import os
import sys
import time

from playwright.sync_api import sync_playwright

_ROT = os.path.dirname(os.path.abspath(__file__))
_URL = 'http://localhost:8000'


def ta_bild(page, kommun_namn, rokkanal, filnamn):
    page.goto(_URL, wait_until='networkidle')
    page.evaluate('() => { startEldstad(); }')
    page.wait_for_timeout(300)
    page.evaluate('(n) => { '
                  'var e = document.getElementById("eld-kommun"); '
                  'if (e) e.value = n; '
                  '}', kommun_namn)
    page.evaluate('() => { eldWizStep(2); }')
    page.wait_for_timeout(300)
    page.evaluate('(v) => { '
                  'var r = document.querySelector("input[name=\\"rokkanal\\"][value=\\"" + v + "\\"]"); '
                  'if (r) { r.checked = true; eldUpdateRokkanal(); } '
                  '}', rokkanal)
    page.wait_for_timeout(800)
    page.screenshot(path=os.path.join(_ROT, filnamn), full_page=True)
    print('skrev', filnamn)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        p = ctx.new_page()
        ta_bild(p, 'Vallentuna', 'invandig',
                'skarm_0115_vallentuna_invandig_upload.png')
        ta_bild(p, 'Norberg', 'invandig',
                'skarm_2321_norberg_invandig_ingen_fasad.png')
        br.close()


if __name__ == '__main__':
    main()
