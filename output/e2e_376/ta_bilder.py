# -*- coding: utf-8 -*-
'''Session 376: tar bilder for stegmataren, steg 2 och fasad-steget.
Situationsplan-bilder renderas separat.'''
import json
import os
import sys
import tempfile
import time

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_UT = os.path.join(os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))


def _kommunkrav():
    return {
        'fasad_text': 'fasadritning',
        'fasadritning_niva_per_rokkanal': {
            'befintlig': 'kravs',
            'invandig': 'kravs',
            'utanpaliggande': 'kravs'}}


def _starta(pw, viewport):
    tmp = tempfile.mkdtemp(prefix='pwprof_')
    ctx = pw.chromium.launch_persistent_context(
        tmp, headless=True, channel='chrome',
        args=['--no-proxy-server'], viewport=viewport)
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    page.set_viewport_size(viewport)
    ctx.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    ctx.route('**/api/actions/kommunkrav/**', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps(_kommunkrav())))
    page.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    return ctx, page


def _init_eldstad(page):
    page.evaluate('''() => {
        startEldstad();
        _KUNDFLODE = true;
        ELD_KOMMUNKRAV = {
            fasad_text: 'fasadritning',
            fasadritning_niva_per_rokkanal: {
                befintlig: 'kravs', invandig: 'kravs',
                utanpaliggande: 'kravs'}};
    }''')
    page.wait_for_timeout(400)


def _steg1_dator():
    with sync_playwright() as pw:
        ctx, page = _starta(pw, {'width': 1280, 'height': 900})
        try:
            _init_eldstad(page)
            page.evaluate('eldWizStep(1)')
            page.wait_for_selector('#eldp1.active', timeout=20000)
            page.screenshot(path=os.path.join(_UT, 'steg1_dator.png'),
                            full_page=True)
            print('steg1_dator.png skapad')
        finally:
            ctx.close()


def _steg2_iphone():
    with sync_playwright() as pw:
        ctx, page = _starta(pw, {'width': 390, 'height': 844})
        try:
            _init_eldstad(page)
            page.evaluate('eldWizStep(2)')
            page.wait_for_selector('#eldp2.active', timeout=20000)
            page.screenshot(path=os.path.join(_UT, 'steg2_iphone.png'),
                            full_page=True)
            print('steg2_iphone.png skapad')
        finally:
            ctx.close()


def _steg4_fasad_dator():
    with sync_playwright() as pw:
        ctx, page = _starta(pw, {'width': 1280, 'height': 900})
        try:
            _init_eldstad(page)
            page.evaluate('''() => {
                eldData = {byggnader: [{on_property: true, area_kvm: 100,
                    coords_sweref: [[100000,200000],[100012,200000],
                        [100012,200008],[100000,200008]], center:[0,0]}]};
                eldPlacement = {x: 6.0, y: 4.0};
                document.getElementById('eld-trakt').value = 'LAHALL';
                document.getElementById('eld-block').value = '12';
                document.getElementById('eld-enhet').value = '9';
                document.getElementById('eld-kommun').value = 'T\u00e4by';
                var vh = document.getElementById('eld-vagghojd-m');
                if (vh) vh.value = '2,6';
                var tl = document.getElementById('eld-taklutning-grader');
                if (tl) tl.value = '27';
                eldWizStep(4);
            }''')
            page.wait_for_selector('#eldp4f.active', timeout=20000)
            page.wait_for_timeout(600)
            page.screenshot(path=os.path.join(_UT, 'steg4_fasad_dator.png'),
                            full_page=True)
            print('steg4_fasad_dator.png skapad')
        finally:
            ctx.close()


if __name__ == '__main__':
    _steg1_dator()
    time.sleep(0.3)
    _steg2_iphone()
    time.sleep(0.3)
    _steg4_fasad_dator()
