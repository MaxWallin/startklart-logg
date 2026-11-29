#!/usr/bin/env python3
'''Session 428 preflight: starta Chrome och hamta /.
   Chrome-sviten i 426 kan ha last chrome — specen kraver preflight
   och vid fel: AVVIKELSE for OQ-punkt 4, ingen e2e.'''
import sys
import time

from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(channel='chrome', headless=True)
        except Exception as e:
            print('PREFLIGHT FEL: chrome launch:', e)
            sys.exit(2)
        try:
            page = browser.new_page()
            r = page.goto('https://startklart.ai/', timeout=30000,
                          wait_until='domcontentloaded')
            status = r.status if r else None
            print('PREFLIGHT HTTP:', status)
            if status != 200:
                print('PREFLIGHT FEL: status != 200')
                sys.exit(3)
            time.sleep(1)
            title = page.title()
            print('PREFLIGHT TITLE:', title)
            print('PREFLIGHT OK')
        finally:
            browser.close()


if __name__ == '__main__':
    main()
