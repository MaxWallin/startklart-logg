# -*- coding: utf-8 -*-
'''Session 255: skarmbild av rivningens kartsteg (flygbild + byggnader).'''
import sys
import time
from playwright.sync_api import sync_playwright


_URL = 'http://localhost:8000'


def _snap(sida_pw, namn, kommun, trakt, block, enhet, bild_sokvag,
          klicka_byggnad=False):
    sida_pw.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    sida_pw.wait_for_timeout(1500)
    sida_pw.on('console', lambda m: print('CONSOLE:', m.type, m.text))
    sida_pw.on('requestfailed', lambda r: print(
        'FAIL:', r.url, r.failure))
    sida_pw.on('request', lambda r: print(
        'REQ:', r.method, r.url, (r.post_data or '')[:200])
        if 'fastighet' in r.url else None)
    sida_pw.on('response', lambda r: print(
        'RESP:', r.status, r.url)
        if 'fastighet' in r.url else None)
    sida_pw.evaluate(
        "() => { startRivning(); "
        "document.getElementById('rv-kommun').value = '" + kommun + "'; "
        "document.getElementById('rv-trakt').value = '" + trakt + "'; "
        "document.getElementById('rv-block').value = '" + block + "'; "
        "document.getElementById('rv-enhet').value = '" + enhet + "'; "
        "rvSearch(); }")
    for _ in range(240):
        aktiv = sida_pw.evaluate(
            "() => { var w2 = document.getElementById('wp2'); "
            "var err = document.getElementById('rv-search-err'); "
            "return {aktiv: w2 && w2.className.indexOf('active')>-1, "
            "err: (err && err.textContent) || ''}; }")
        if aktiv['aktiv']:
            break
        if aktiv['err']:
            print('SOKFEL:', aktiv['err'])
            break
        time.sleep(0.5)
    sida_pw.wait_for_selector(
        '#rv-map img.leaflet-image-layer', timeout=60000)
    for _ in range(60):
        n = sida_pw.evaluate(
            '() => (window.rvLayers && rvLayers.bldgs) '
            '? rvLayers.bldgs.length : 0')
        if n > 0:
            break
        time.sleep(0.25)
    sida_pw.wait_for_timeout(1500)
    if klicka_byggnad:
        sida_pw.evaluate(
            '() => { for (var i = 0; i < rvData.byggnader.length; i++) '
            '{ if (rvData.byggnader[i].on_property) { '
            'selectBuilding(rvData.byggnader[i], i, rvLayers.bldgs[i]); '
            'break; } } }')
        sida_pw.wait_for_timeout(500)
    sida_pw.locator('#rv-map').screenshot(path=bild_sokvag)
    print('SKREV ' + bild_sokvag + ' (byggnader=' + str(n) + ')')


def main():
    etikett = sys.argv[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        p = ctx.new_page()
        if etikett == '0162':
            _snap(p, '0162', 'Danderyd', 'MENJA', '', '6',
                  'output/korningar/255/fore_0162.png')
        elif etikett == '0160':
            _snap(p, '0160', 'T\u00e4by', 'LAH\u00c4LL', '12', '9',
                  'output/korningar/255/fore_0160.png')
        elif etikett == '0162_efter':
            _snap(p, '0162', 'Danderyd', 'MENJA', '', '6',
                  'output/korningar/255/efter_0162.png')
        elif etikett == '0160_efter':
            _snap(p, '0160', 'T\u00e4by', 'LAH\u00c4LL', '12', '9',
                  'output/korningar/255/efter_0160.png')
        elif etikett == '0162_vald':
            _snap(p, '0162', 'Danderyd', 'MENJA', '', '6',
                  'output/korningar/255/efter_0162_vald.png',
                  klicka_byggnad=True)
        br.close()


if __name__ == '__main__':
    main()
