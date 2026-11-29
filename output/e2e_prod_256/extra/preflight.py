#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Preflight: nar example.com och startklart.ai med Playwright + Chrome.'''
from playwright.sync_api import sync_playwright


def _test(sida, url, out_png):
    try:
        resp = sida.goto(url, wait_until='domcontentloaded', timeout=30000)
        status = resp.status if resp else 0
        sida.screenshot(path=out_png, full_page=False)
        print('OK %s HTTP %s -> %s' % (url, status, out_png))
    except Exception as e:
        print('FEL %s: %s' % (url, e))


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context()
        p = ctx.new_page()
        _test(p, 'https://example.com/', 'output/e2e_prod_256/extra/preflight_example.png')
        _test(p, 'https://startklart.ai/', 'output/e2e_prod_256/extra/preflight_startklart.png')
        br.close()


if __name__ == '__main__':
    main()
