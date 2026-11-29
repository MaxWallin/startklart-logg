'''Skarmbilder for XA kontroll 1-2. Chrome med --no-proxy-server.'''
import sys
from pathlib import Path
HAR = Path(__file__).resolve().parent
ROT = HAR.parent.parent.parent
KOD = (ROT / 'lokal_hemligt' / 'pilotkod_e2e.txt').read_text().strip()

from playwright.sync_api import sync_playwright

URL = 'https://startklart.ai'


def _goto(sida, path):
    sida.goto(URL + path, wait_until='domcontentloaded', timeout=60000)
    sida.wait_for_timeout(1500)


def kor():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True, args=['--no-proxy-server'])
        try:
            # 1a. Utan cookie, dator
            ctx = br.new_context(viewport={'width': 1280, 'height': 900})
            s = ctx.new_page()
            _goto(s, '/')
            s.screenshot(path=str(HAR / 'startsida_utan_kod_dator.png'), full_page=True)
            ctx.close()

            # 1b. Utan cookie, iPhone
            ctx = br.new_context(viewport={'width': 390, 'height': 844})
            s = ctx.new_page()
            _goto(s, '/')
            s.screenshot(path=str(HAR / 'startsida_utan_kod_iphone.png'), full_page=True)
            ctx.close()

            # 2. Med e2e-kod via kodrutan
            ctx = br.new_context(viewport={'width': 1280, 'height': 900})
            s = ctx.new_page()
            _goto(s, '/')
            s.fill('#pilot-input', KOD)
            s.click('#pilot-form button[type=submit]')
            s.wait_for_timeout(2500)
            s.screenshot(path=str(HAR / 'startsida_med_kod.png'), full_page=True)
            ctx.close()
            br.close()
        except Exception as e:
            print('FEL:', e)
            try:
                s.screenshot(path=str(HAR / 'fel_debug.png'))
            except Exception:
                pass
            br.close()
            raise


if __name__ == '__main__':
    kor()
    print('KLAR')
