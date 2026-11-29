# -*- coding: utf-8 -*-
'''Session 292: skarmbilder for pilotrutan (med/utan cookie) och
rivningens sista sida (med/utan materialinventering). Dator + iPhone.'''
import os
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_UT = pathlib.Path(__file__).resolve().parent
_KOD = 'bild292'


def _ny_ctx(pw, viewport):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=viewport)
    return br, ctx


def _goto(page, url):
    for i in range(4):
        try:
            page.goto(url, timeout=20000, wait_until='domcontentloaded')
            return
        except Exception as e:
            if i == 3:
                raise
            time.sleep(1.0)


def _logga_in(page):
    r = page.evaluate(
        'async (k) => { const r = await fetch("/api/pilot/kod",'
        ' {method:"POST",credentials:"same-origin",'
        'headers:{"Content-Type":"application/json"},'
        'body: JSON.stringify({kod:k})}); return r.status; }', _KOD)
    assert r == 200, r


def pilotbilder():
    with sync_playwright() as pw:
        for vp, namn in (({'width': 1280, 'height': 900}, 'dator'),
                          ({'width': 390, 'height': 844}, 'iphone')):
            br, ctx = _ny_ctx(pw, vp)
            page = ctx.new_page()
            _goto(page, _URL + '/')
            page.wait_for_selector('#pilot-kodruta', state='visible',
                                    timeout=10000)
            page.screenshot(path=str(_UT / ('pilotruta_utan_cookie_%s.png' % namn)),
                            full_page=True)
            _logga_in(page)
            page.reload()
            page.wait_for_selector('#pilot-info', state='visible', timeout=5000)
            page.screenshot(path=str(_UT / ('pilotruta_med_cookie_%s.png' % namn)),
                            full_page=True)
            br.close()


def _vanta_karta(page):
    for _ in range(60):
        if page.evaluate(
                '() => !!(window.rvData && (rvData.byggnader || []).length)'):
            return True
        time.sleep(0.5)
    return False


def _gor_rivning(page, med_material):
    page.wait_for_selector('#view-rivning', state='visible', timeout=10000)
    page.select_option('#rv-kommun', label='Danderyd')
    page.fill('#rv-trakt', 'DJURSHOLM')
    page.fill('#rv-block', '2')
    page.fill('#rv-enhet', '432')
    page.click('#btn-sok')
    assert _vanta_karta(page), 'kartdata kom inte'
    page.evaluate(
        '() => { var b=(rvData.byggnader||[]).find(x=>x.on_property)||rvData.byggnader[0];'
        ' if(!b) return; selectBuilding(b,0,null);'
        ' document.getElementById("btn-map-next").disabled=false; wizStep(3); }')
    page.wait_for_selector('#wp3', state='visible', timeout=5000)
    page.wait_for_selector('#btn-rv-next', state='visible', timeout=5000)
    page.click('#btn-rv-next')
    page.wait_for_selector('#wpm', state='visible', timeout=5000)
    if med_material:
        for k in ('asbest', 'pcb', 'bly', 'kvicksilver', 'koldmedier',
                   'impregnerat_tra', 'tjarpapp', 'elektronik', 'oljetank',
                   'ovrigt'):
            page.evaluate(
                '(k) => { var r=document.querySelector("input[name=mat-"+k+"][value=Nej]");'
                ' if(r){ r.checked=true; r.dispatchEvent(new Event("change")); } }', k)
        page.click('#btn-mat-next')
    else:
        page.evaluate('() => wizStep(4)')
    page.wait_for_selector('#wp4', state='visible', timeout=5000)
    page.wait_for_selector('#btn-gen', state='visible', timeout=5000)
    page.click('#btn-gen')
    page.wait_for_selector('#rv-zip-link:not(.hidden)', timeout=60000)


def rivningsbilder():
    with sync_playwright() as pw:
        for vp, namn in (({'width': 1280, 'height': 900}, 'dator'),
                          ({'width': 390, 'height': 844}, 'iphone')):
            for med_mat, suffix in ((True, 'med_material'),
                                     (False, 'utan_material')):
                br, ctx = _ny_ctx(pw, vp)
                page = ctx.new_page()
                _goto(page, _URL + '/')
                page.wait_for_selector('#pilot-kodruta', state='visible',
                                        timeout=10000)
                _logga_in(page)
                page.reload()
                page.evaluate(
                    '() => { if(typeof startRivning==="function") startRivning(); }')
                try:
                    _gor_rivning(page, med_material=med_mat)
                except Exception as e:
                    print('fel %s %s: %s' % (namn, suffix, e))
                page.screenshot(
                    path=str(_UT / ('sistasidan_%s_%s.png' % (suffix, namn))),
                    full_page=True)
                br.close()


def main():
    _UT.mkdir(parents=True, exist_ok=True)
    pilotbilder()
    rivningsbilder()
    for p in sorted(_UT.glob('*.png')):
        print('%s %d bytes' % (p.name, p.stat().st_size))


if __name__ == '__main__':
    sys.exit(main())
