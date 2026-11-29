#!/usr/bin/env python3
'''Session 403: iPhone-bild av steg 2 med invandig vald.'''
import os

from playwright.sync_api import sync_playwright

OUT = 'output/e2e_403/steg2_rokkanal_iphone.png'
URL = 'http://localhost:8000'


def _kor():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(
            viewport={'width': 390, 'height': 844},
            device_scale_factor=2)
        p = ctx.new_page()
        p.goto(URL, wait_until='domcontentloaded', timeout=60000)
        p.wait_for_timeout(2000)
        p.evaluate('''() => {
            startEldstad();
            eldWizStep(2);
            var r = document.querySelector(
                'input[name="rokkanal"][value="invandig"]');
            if (r) { r.checked = true; eldUpdateRokkanal(); }
            var row = r ? r.closest('label') : null;
            if (row) { row.scrollIntoView({block: 'center'}); }
        }''')
        p.wait_for_timeout(500)
        p.screenshot(path=OUT, full_page=False)
        br.close()
    print('OK %s' % OUT)


if __name__ == '__main__':
    _kor()
