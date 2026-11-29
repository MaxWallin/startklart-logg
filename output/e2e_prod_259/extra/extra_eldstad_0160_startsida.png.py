'''Extra 2 + 4: Eldstadspilotruta for 0160 (ska vara ofordrad -
"din installator") + Startsidans kort.
'''
import os
import sys
from playwright.sync_api import sync_playwright

HAR = os.path.dirname(os.path.abspath(__file__))
BAS = 'https://startklart.ai'


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(viewport={'width': 1600, 'height': 1200})
        p = ctx.new_page()
        p.goto(BAS, wait_until='domcontentloaded')
        p.wait_for_timeout(500)
        p.wait_for_selector('#pilot-grid button')
        p.screenshot(path=os.path.join(HAR, 'startsida.png'),
                     full_page=False)
        start_text = p.evaluate(
            "document.getElementById('pilot-info').innerText")
        print('startsidan pilot-info:', repr(start_text))

        knappar = p.query_selector_all('#pilot-grid button')
        eld = None
        for b in knappar:
            if 'Eldstad' in (b.text_content() or ''):
                eld = b
                break
        if not eld:
            print('FEL: hittar inte Eldstad-kort')
            br.close()
            return 1
        eld.click()
        p.wait_for_selector('#view-eldstad:not(.hidden)', timeout=10000)
        p.wait_for_selector('#eld-pilot-info:not(.hidden)', timeout=10000)
        # valj Taby 0160 for att veckla ut pilotrutan for den kommunen
        p.select_option('#eld-kommun', label='Täby')
        p.wait_for_timeout(500)
        eld_text = p.evaluate(
            "document.querySelector('#eld-pilot-info p').textContent")
        print('eld-pilot-info text (0160):', repr(eld_text))
        p.screenshot(path=os.path.join(HAR, 'pilot_eldstad.png'),
                     full_page=False)
        br.close()
    return 0


if __name__ == '__main__':
    sys.exit(main())
