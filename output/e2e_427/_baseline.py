# -*- coding: utf-8 -*-
'''Baseline-skarmbild av 186 utan 427-rattning.'''
import json
from playwright.sync_api import sync_playwright


def _jr(route, body):
    route.fulfill(status=200, content_type='application/json', body=body)


with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    p = br.new_context().new_page()
    p.route('**/api/mejl/status', lambda r: _jr(r, json.dumps({'aktiv': False, 'kundflode': True})))
    p.route('**/api/actions/resolve', lambda r: _jr(r, json.dumps({'legal_type': 'anmalan', 'documents': [], 'reason': ''})))
    def _d(route):
        p.wait_for_timeout(3000)
        _jr(route, json.dumps({'run_id': 't', 'warnings': [], 'saknade': []}))
    p.route('**/api/generate/eldstad', _d)
    p.goto('http://localhost:8000', wait_until='networkidle')
    p.wait_for_function('window._KUNDFLODE === true')
    p.evaluate("() => { startEldstad(); eldFetchKommunkrav('0160'); }")
    p.wait_for_function('ELD_KOMMUNKRAV !== null')
    p.evaluate("() => { document.getElementById('eldp4f').className = 'wiz-panel active'; }")
    btn = p.locator('#eld-btn-fasad-next')
    btn.scroll_into_view_if_needed()
    btn.click(no_wait_after=True)
    p.wait_for_timeout(400)
    har = p.evaluate('() => !!document.querySelector("#eld-btn-fasad-next-inner .spin")')
    dis = p.evaluate('() => document.getElementById("eld-btn-fasad-next").disabled')
    err = p.evaluate("() => { var e = document.getElementById('eld-fasad-err'); return e ? {hidden: e.classList.contains('hidden'), text: e.textContent} : null; }")
    rokkanal = p.evaluate("() => { var el = document.querySelector('input[name=rokkanal]:checked'); return el ? el.value : 'befintlig (default)'; }")
    bh_val = p.evaluate("() => { var el = document.getElementById('eld-befintlig-hojd-m'); return el ? el.value : null; }")
    print('spin={} disabled={} rokkanal={} befintlig_hojd={}'.format(har, dis, rokkanal, repr(bh_val)))
    print('err_rad={}'.format(err))
    p.screenshot(path='output/e2e_427/baseline_spard_knapp.png', full_page=False)
    br.close()
