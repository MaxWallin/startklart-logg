from playwright.sync_api import sync_playwright
import json
import os

OUT = '/Users/max/StartKlart/output/korningar/662'
URL = 'http://127.0.0.1:8000/'


def jresp(route, body):
    route.fulfill(status=200, content_type='application/json', body=body)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        p = ctx.new_page()
        p.route('**/api/mejl/status',
                lambda r: jresp(r, json.dumps({'aktiv': False, 'kundflode': True})))
        p.goto(URL, wait_until='networkidle')
        p.wait_for_function('window._KUNDFLODE === true')
        p.screenshot(path=os.path.join(OUT, 'steg1_vald_byggnad.png'), full_page=True)
        p.evaluate('() => { if (typeof eldStartaSteg2 === "function") eldStartaSteg2(); }')
        p.wait_for_timeout(500)
        p.screenshot(path=os.path.join(OUT, 'steg2_produktval.png'), full_page=True)
        br.close()


if __name__ == '__main__':
    main()
