# -*- coding: utf-8 -*-
'''Session 459: screenshot av rivningens banner nar byggnadsarea saknas.'''
import os

from playwright.sync_api import sync_playwright


_UT = os.path.dirname(os.path.abspath(__file__))
_BASE = os.environ.get('STARTKLART_URL', 'http://127.0.0.1:9000')


def _tom(route):
    route.fulfill(status=200, content_type='text/plain', body='')


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 420, 'height': 900})
        p = ctx.new_page()
        p.route('**/unpkg.com/**', _tom)
        p.route('**/*.tile.openstreetmap.org/**', _tom)
        p.route('**/tile.openstreetmap.org/**', _tom)
        p.goto(_BASE + '/static/index.html')
        p.wait_for_load_state('load')
        p.evaluate(
            "document.getElementById('view-cats').classList.add('hidden');"
            "document.getElementById('view-actions').classList.add('hidden');"
            "document.getElementById('view-rivning').classList.remove('hidden');"
            "wizStep(3);")
        p.wait_for_timeout(200)
        p.evaluate('(val) => rvPlanKlick(val)', 'nej')
        p.evaluate('(v) => { document.getElementById("rv-area").value = v; }', '')
        p.evaluate('async () => { await renderBedomning(); }')
        p.wait_for_timeout(600)
        banner = p.query_selector('#result-banner')
        banner.scroll_into_view_if_needed()
        p.wait_for_timeout(200)
        box = banner.bounding_box()
        print('BOX:', box)
        if box and box['width'] > 0 and box['height'] > 0:
            p.screenshot(
                path=os.path.join(_UT, 'rivning_utan_area.png'),
                clip={'x': max(0, box['x']), 'y': max(0, box['y']),
                      'width': min(box['width'], 418),
                      'height': min(box['height'] + 20, 400)})
        else:
            p.screenshot(path=os.path.join(_UT, 'rivning_utan_area.png'),
                         full_page=False)
        html = p.evaluate(
            "() => document.getElementById('result-banner').innerText")
        print('BANNER:', html)
        br.close()


if __name__ == '__main__':
    main()
