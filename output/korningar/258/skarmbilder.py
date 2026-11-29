# -*- coding: utf-8 -*-
'''Skarmbilder for session 258: rivning + eldstad pilotrutor.'''
import json
import sys

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_OUT = '/Users/max/StartKlart/output/korningar/258'


def _foto(p, el_id, path):
    el = p.query_selector('#' + el_id)
    if not el:
        raise SystemExit('saknar #' + el_id)
    el.screenshot(path=path)
    txt = p.evaluate(
        "(id) => { var e = document.getElementById(id);"
        " return e ? (e.querySelector('p') || {}).textContent : ''; }",
        el_id)
    return txt


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        p = ctx.new_page()
        p.route('**/api/mejl/status', lambda route: route.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': False, 'kundflode': True})))
        p.goto(_URL, wait_until='domcontentloaded')
        p.wait_for_timeout(600)
        p.evaluate('startRivning();')
        p.wait_for_timeout(400)
        rv = _foto(p, 'rv-pilot-info', _OUT + '/pilot_rivning.png')
        p.goto(_URL, wait_until='domcontentloaded')
        p.wait_for_timeout(600)
        p.evaluate('startEldstad();')
        p.wait_for_timeout(400)
        eld = _foto(p, 'eld-pilot-info', _OUT + '/pilot_eldstad.png')
        br.close()
        sys.stdout.write('RV: ' + rv + '\n')
        sys.stdout.write('ELD: ' + eld + '\n')


if __name__ == '__main__':
    main()
