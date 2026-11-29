'''Skarmbilder for VN kontroll 1, 3, 5. Chrome med --no-proxy-server.'''
import sys
from pathlib import Path
HAR = Path(__file__).resolve().parent

from playwright.sync_api import sync_playwright

URL = 'https://startklart.ai'


def _skarm(sida, namn, viewport):
    sida.set_viewport_size(viewport)
    sida.goto(URL + '/', wait_until='domcontentloaded', timeout=60000)
    sida.wait_for_timeout(1500)
    sida.screenshot(path=str(HAR / namn), full_page=True)


def kor():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True, args=['--no-proxy-server'])
        try:
            ctx = br.new_context()
            s = ctx.new_page()
            # 1. Utan cookie, dator
            _skarm(s, 'startsida_utan_kod_dator.png', {'width': 1280, 'height': 900})
            # 1. Utan cookie, iPhone
            _skarm(s, 'startsida_utan_kod_iphone.png', {'width': 390, 'height': 844})
            # 3. Fel kod (via POST som frontend gor)
            s.set_viewport_size({'width': 1280, 'height': 900})
            s.goto(URL + '/', wait_until='domcontentloaded', timeout=60000)
            s.wait_for_timeout(1000)
            s.fill('#pilot-input', 'absurd_fel_kod_xyz')
            s.click('#pilot-form button[type=submit]')
            s.wait_for_timeout(2000)
            s.screenshot(path=str(HAR / 'fel_kod.png'), full_page=True)
            # 5. /pilotkoder utan cookie
            s.goto(URL + '/pilotkoder', wait_until='domcontentloaded', timeout=60000)
            s.wait_for_timeout(1500)
            s.screenshot(path=str(HAR / 'pilotkoder_utan_kod.png'), full_page=True)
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
