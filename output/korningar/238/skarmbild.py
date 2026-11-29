# -*- coding: utf-8 -*-
'''Session 238: skarmbilder av rivningens kartsteg.

Argument:
  kommun trakt block enhet namn viewport_w viewport_h
'''
import sys
from playwright.sync_api import sync_playwright


def kor(kommun, trakt, block, enhet, namn, w, h):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', headless=True)
        ctx = browser.new_context(viewport={'width': w, 'height': h})
        p = ctx.new_page()
        p.goto('http://localhost:8000', wait_until='domcontentloaded',
               timeout=60000)
        p.wait_for_timeout(1500)
        p.evaluate('startRivning();')
        p.wait_for_selector('#view-rivning', timeout=10000)
        p.evaluate(
            'kv => { var s = document.getElementById("rv-kommun"); '
            's.value = kv; s.dispatchEvent(new Event("change")); }',
            kommun)
        p.fill('#rv-trakt', trakt)
        p.fill('#rv-block', block)
        p.fill('#rv-enhet', enhet)
        p.click('#btn-sok')
        p.wait_for_selector('#wp2.active', timeout=60000)
        p.wait_for_selector('#rv-map img.leaflet-image-layer', timeout=90000)
        p.wait_for_timeout(2000)
        p.locator('#rv-map').screenshot(
            path='output/korningar/238/' + namn + '_fore.png')
        for _ in range(6):
            p.locator('#rv-map .leaflet-control-zoom-out').click(force=True)
            p.wait_for_timeout(200)
        p.wait_for_timeout(500)
        p.locator('#rv-map').screenshot(
            path='output/korningar/238/' + namn + '_efter_utzoom.png')
        browser.close()


if __name__ == '__main__':
    kor(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4],
        sys.argv[5], int(sys.argv[6]), int(sys.argv[7]))
