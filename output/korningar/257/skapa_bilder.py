# -*- coding: utf-8 -*-
'''Session 257 skarmbilder: pilot_rivning.png, laddning_0162.png, karta_0162.png.'''
import json
import time
from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_OUT = 'output/korningar/257'

_PNG = ('data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJ'
        'AAAADUlEQVR42mNk+M9QDwAEhQGAhKmMIQAAAABJRU5ErkJggg==')

_SVAR = {'image': _PNG, 'bounds': [[59.33, 18.07], [59.34, 18.08]]}


def _mejl_status_kundflode(route):
    route.fulfill(status=200, content_type='application/json',
                  body=json.dumps({'aktiv': False, 'kundflode': True}))


def _pilot_rivning():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        p = br.new_context(viewport={'width': 1280, 'height': 900}).new_page()
        p.route('**/api/mejl/status', _mejl_status_kundflode)
        p.goto(_URL, wait_until='domcontentloaded')
        p.wait_for_timeout(600)
        p.evaluate('startRivning()')
        p.wait_for_timeout(400)
        p.locator('#rv-pilot-info').screenshot(path=_OUT + '/pilot_rivning.png')
        br.close()


_PATCH = """
(() => {
  var _of = window.fetch;
  window.fetch = function(u, o) {
    if (u && String(u).indexOf('/ortofoto') !== -1) {
      return new Promise(function(res) {
        setTimeout(function() {
          res(new Response(JSON.stringify(""" + json.dumps(_SVAR) + """),
            {status: 200, headers: {'content-type': 'application/json'}}));
        }, 3000);
      });
    }
    return _of(u, o);
  };
})();
"""


def _laddning_och_karta():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        p = br.new_context(viewport={'width': 1280, 'height': 900}).new_page()
        p.add_init_script(_PATCH)
        p.goto(_URL, wait_until='domcontentloaded')
        p.wait_for_timeout(600)
        p.evaluate('''() => {
            rvData = {coords: [[59.33,18.07],[59.34,18.07],[59.34,18.08]],
                      byggnader: []};
            rvMapInit = false;
            startRivning();
            wizStep(2);
        }''')
        p.wait_for_timeout(600)
        p.locator('#rv-map').screenshot(path=_OUT + '/laddning_0162.png')
        p.wait_for_timeout(5000)
        p.locator('#rv-map').screenshot(path=_OUT + '/karta_0162.png')
        br.close()


if __name__ == '__main__':
    _pilot_rivning()
    _laddning_och_karta()
    print('klart')
