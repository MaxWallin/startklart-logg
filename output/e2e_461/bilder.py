# -*- coding: utf-8 -*-
'''Session 461: bilder for rivningens banner och kontrollplan.

- rivning_utan_area.png: banner nar area saknas, plan=nej.
- rivning_vet_ej.png: banner nar detaljplan=Vet ej, area=60.
- kontrollplan_rivning_sida1.png: 120 dpi via riktiga /api/generate/kontrollplan_rivning
  med trakt=LAH\u00c4LL s\u00e5 full_beteckning ger 'T\u00e4by Lah\u00e4ll 12:9'.
'''
import json
import os
import urllib.request

import pymupdf
from playwright.sync_api import sync_playwright


_UT = os.path.dirname(os.path.abspath(__file__))
_BASE = os.environ.get('STARTKLART_URL', 'http://127.0.0.1:8000')


def _tom(route):
    route.fulfill(status=200, content_type='text/plain', body='')


def _banner_png(planval, area_val, filnamn):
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
        p.evaluate('(val) => rvPlanKlick(val)', planval)
        p.evaluate('(v) => { document.getElementById("rv-area").value = v; }',
                   str(area_val))
        p.evaluate('async () => { await renderBedomning(); }')
        p.wait_for_timeout(600)
        banner = p.query_selector('#result-banner')
        banner.scroll_into_view_if_needed()
        p.wait_for_timeout(200)
        box = banner.bounding_box()
        out = os.path.join(_UT, filnamn)
        if box and box['width'] > 0 and box['height'] > 0:
            p.screenshot(
                path=out,
                clip={'x': max(0, box['x']), 'y': max(0, box['y']),
                      'width': min(box['width'], 418),
                      'height': min(box['height'] + 20, 400)})
        else:
            p.screenshot(path=out, full_page=False)
        text = p.evaluate(
            "() => document.getElementById('result-banner').innerText")
        print('%s: %r' % (filnamn, text))
        br.close()


def _kontrollplan_png():
    body = json.dumps({
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'kommun_kod': '0160',
        'byggnadstyp': 'Garage',
        'area_kvm': 30.0,
    }).encode('utf-8')
    req = urllib.request.Request(
        _BASE + '/api/generate/kontrollplan_rivning',
        data=body,
        headers={'Content-Type': 'application/json'},
        method='POST')
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode('utf-8'))
    rel = data['file']
    repo = os.path.dirname(os.path.dirname(_UT))
    pdf_path = os.path.join(repo, 'startklart', 'output', rel)
    pdf_path = os.path.abspath(pdf_path)
    print('PDF:', pdf_path)
    doc = pymupdf.open(pdf_path)
    p0 = doc[0]
    m = pymupdf.Matrix(120 / 72.0, 120 / 72.0)
    pix = p0.get_pixmap(matrix=m)
    out = os.path.join(_UT, 'kontrollplan_rivning_sida1.png')
    pix.save(out)
    doc.close()
    print('OK:', out)


def main():
    _banner_png('nej', '', 'rivning_utan_area.png')
    _banner_png('vet', 60, 'rivning_vet_ej.png')
    _kontrollplan_png()


if __name__ == '__main__':
    main()
