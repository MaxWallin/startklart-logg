#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Engangsskript 253 extra 3: skarmbild av startsidan pa produktion.'''
import os
import sys
from playwright.sync_api import sync_playwright

BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1280, 'height': 1024})
        page = ctx.new_page()
        page.goto(BAS + '/', wait_until='commit', timeout=60000)
        page.wait_for_selector('#pilot-grid .pilot-card', state='visible',
                               timeout=30000)
        import time
        time.sleep(2.0)
        png = os.path.join(UT, 'startsida.png')
        page.screenshot(path=png, full_page=True)
        print('startsida:', png)
        kort = page.evaluate(
            "() => Array.from(document.querySelectorAll('#pilot-grid .pilot-card'))"
            ".map(c => ({ id: c.getAttribute('data-pilot-id'),"
            " title: (c.querySelector('h3')||{}).textContent||'',"
            " disabled: c.classList.contains('disabled')||c.hasAttribute('disabled') }))")
        print('kort:', kort)
        br.close()


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('FEL: %s' % e, file=sys.stderr)
        sys.exit(1)
