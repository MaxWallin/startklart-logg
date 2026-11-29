'''Extra iPhone-bild: befintlig skorsten vald + hojdreglaget 1,0 m.'''
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
import e2e_prod
from pw_prod import satt_pilotcookie

sys.path.insert(0, HAR)
import skript_eldstad_ui as hjalp

BAS = 'https://startklart.ai'
UT = os.path.join(HAR, 'extra')


def _kor():
    with sync_playwright() as pw:
        br = pw.chromium.launch(
            headless=True, channel='chrome', args=['--no-proxy-server']
        )
        ctx = br.new_context(
            viewport={'width': 390, 'height': 844},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True,
            user_agent=(
                'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) '
                'AppleWebKit/605.1.15 (KHTML, like Gecko) '
                'Version/17.0 Mobile/15E148 Safari/604.1'
            ),
        )
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle')

        hjalp._till_steg2(page, 'befintlig')
        hjalp._till_fasadsteget_fran_steg2(page)
        print('stegmatare_befintlig_iph=%r' % hjalp._stegmatare_aktiv(page))

        page.evaluate(
            '(function(){var a=document.getElementById("eld-befintlig-justera-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.4)
        v = page.evaluate(
            '(function(){var e=document.getElementById("eld-befintlig-hojd-m");'
            'return e?e.value:null;})()'
        )
        print('befintlig_default_iph=%r' % v)
        e2e_prod._losa_header(page)
        page.screenshot(
            path=os.path.join(UT, 'steg3_befintlig_iphone.png'),
            full_page=True
        )
        ctx.close()
        br.close()


if __name__ == '__main__':
    _kor()
