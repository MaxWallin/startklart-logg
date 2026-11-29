'''Playwright-skript: steg1-bilder iPhone + dator + sok Uven 3.
Chrome med --no-proxy-server. TLS-verifiering ror vi aldrig.
'''
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
from pw_prod import satt_pilotcookie, starta_chrome

BAS = 'https://startklart.ai'
UT = os.path.join(ROT, 'output', 'e2e_prod_344', 'extra')
os.makedirs(UT, exist_ok=True)


def _oppna_eldstad(page):
    page.wait_for_selector('[data-pilot-id="eldstad"]', timeout=30000)
    page.click('[data-pilot-id="eldstad"]')
    page.wait_for_selector('#view-eldstad:not(.hidden)', timeout=30000)


def _oppna_rivning(page):
    page.wait_for_selector('[data-pilot-id="rivning"]', timeout=30000)
    page.click('[data-pilot-id="rivning"]')
    page.wait_for_selector('#view-rivning:not(.hidden)', timeout=30000)


def _valj_kommun(page, kommun_namn, kommun_kod):
    with page.expect_response(
        lambda r: '/api/actions/kommunkrav/' + kommun_kod in r.url,
        timeout=30000,
    ):
        page.select_option('#eld-kommun', kommun_namn)


def kor():
    with sync_playwright() as pw:
        br, ctx, teardown = starta_chrome(pw, 'ny_profil')
        try:
            ctx.set_default_timeout(30000)

            # iPhone 390x844: eldstad steg 1
            ip = ctx.new_page()
            ip.set_viewport_size({'width': 390, 'height': 844})
            satt_pilotcookie(ip, BAS)
            ip.goto(BAS, wait_until='domcontentloaded')
            ip.wait_for_load_state('networkidle')
            _oppna_eldstad(ip)
            time.sleep(0.6)
            ip.screenshot(path=os.path.join(UT, 'steg1_eld_iphone.png'),
                          full_page=False)
            print('skrev steg1_eld_iphone.png')

            # Norrtalje + Uven 3
            _valj_kommun(ip, 'Norrtälje', '0188')
            time.sleep(0.3)
            ip.fill('#eld-trakt', 'Uven')
            ip.fill('#eld-enhet', '3')
            ip.fill('#eld-block', '')
            with ip.expect_response(
                lambda r: '/fastighet/search' in r.url, timeout=30000
            ) as resp_info:
                ip.click('#eld-btn-sok')
            r = resp_info.value
            print('fastighet/search status=%s' % r.status)
            try:
                ip.wait_for_selector('#eldp2', state='visible', timeout=30000)
                print('eldp2 synlig')
            except Exception as e:
                print('vantade pa eldp2: %s' % e)
            time.sleep(1.0)
            ip.screenshot(path=os.path.join(UT, 'steg2_uven3_iphone.png'),
                          full_page=False)
            print('skrev steg2_uven3_iphone.png')
            ip.close()

            # iPhone rivning steg 1
            ip2 = ctx.new_page()
            ip2.set_viewport_size({'width': 390, 'height': 844})
            satt_pilotcookie(ip2, BAS)
            ip2.goto(BAS, wait_until='domcontentloaded')
            ip2.wait_for_load_state('networkidle')
            _oppna_rivning(ip2)
            time.sleep(0.6)
            ip2.screenshot(path=os.path.join(UT, 'steg1_rv_iphone.png'),
                           full_page=False)
            print('skrev steg1_rv_iphone.png')
            ip2.close()

            # Dator 1280x900: eldstad steg 1
            dp = ctx.new_page()
            dp.set_viewport_size({'width': 1280, 'height': 900})
            satt_pilotcookie(dp, BAS)
            dp.goto(BAS, wait_until='domcontentloaded')
            dp.wait_for_load_state('networkidle')
            _oppna_eldstad(dp)
            time.sleep(0.6)
            dp.screenshot(path=os.path.join(UT, 'steg1_eld_dator.png'),
                          full_page=False)
            print('skrev steg1_eld_dator.png')
            dp.close()
        finally:
            teardown()

    print('KLAR')


if __name__ == '__main__':
    kor()
