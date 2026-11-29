# -*- coding: utf-8 -*-
'''Skarmbilder for session 664: steg 1 Vald byggnad + steg 2 eldstadsmodell.'''
import json
import os
from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_OUT = os.path.dirname(os.path.abspath(__file__))


def _jr(route, body):
    route.fulfill(status=200, content_type='application/json', body=body)


def _bild_steg1(p):
    p.evaluate(
        "() => {"
        " startEldstad();"
        " document.getElementById('eld-steg1-efter-sok').classList.remove('hidden');"
        " document.getElementById('eld-sel-sub').textContent = "
        "  '\u00c5rhult 1:1 \u00b7 125 m\u00b2 byggnadsarea';"
        " document.getElementById('eld-sel-bya-hint').style.display = '';"
        " document.getElementById('eld-sel-bldg-card').scrollIntoView();"
        "}"
    )
    p.wait_for_timeout(300)
    p.screenshot(path=os.path.join(_OUT, 'steg1_vald_byggnad.png'),
                 full_page=False)


def _bild_steg2(p):
    p.evaluate("() => { eldFetchKommunkrav('0160'); }")
    p.wait_for_function('ELD_KOMMUNKRAV !== null')
    p.evaluate(
        "() => { document.getElementById('eldp2').className = 'wiz-panel active';"
        " eldLaddaVarumarken(); }"
    )
    p.wait_for_function('ELD_VARUMARKEN && ELD_VARUMARKEN.length > 0')
    p.evaluate(
        "() => {"
        " var grid = document.getElementById('eld-brand-grid');"
        " var btn = Array.from(grid.querySelectorAll('.brand-card'))"
        "   .find(b => b.textContent === 'Contura');"
        " eldBrandSelect('Contura', btn);"
        "}"
    )
    p.wait_for_function('ELD_MODELLER && ELD_MODELLER.length > 0')
    p.evaluate(
        "() => {"
        " var sel = document.getElementById('eld-mod-sel');"
        " for (var i = 0; i < sel.options.length; i++) {"
        "  if (sel.options[i].textContent === '110') {"
        "   sel.value = sel.options[i].value;"
        "   eldModChange();"
        "   return;"
        "  }"
        " }"
        "}"
    )
    p.wait_for_function(
        "() => { var el = document.getElementById('eld-matt-ruta');"
        " return el && el.textContent.indexOf('5 kW') >= 0; }"
    )
    p.locator('#eld-matt-ruta').scroll_into_view_if_needed()
    p.screenshot(path=os.path.join(_OUT, 'steg2_eldstadsmodell.png'),
                 full_page=False)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        p = ctx.new_page()
        p.route(
            '**/api/mejl/status',
            lambda r: _jr(r, json.dumps({'aktiv': False, 'kundflode': True}))
        )
        p.goto(_URL, wait_until='networkidle')
        p.wait_for_function('window._KUNDFLODE === true')
        _bild_steg1(p)
        _bild_steg2(p)
        br.close()
    print('BILDER_OK')


if __name__ == '__main__':
    main()
