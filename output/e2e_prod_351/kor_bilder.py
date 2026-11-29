'''Bildkontroll av nummerfaltet i steg 1 pa produktion.
Playwright genom webbgranssnittet, kod inmatad via /api/pilot/kod.
Chrome: channel chrome, args --no-proxy-server, wait_until domcontentloaded.
TLS-verifiering ror vi aldrig.
'''
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
from pw_prod import satt_pilotcookie

BAS = 'https://startklart.ai'
UT = os.path.join(HAR, 'extra')
os.makedirs(UT, exist_ok=True)


def _oppna_eldstad(page):
    page.evaluate('''() => {
        if (typeof startEldstad === 'function') { startEldstad(); }
    }''')


def _oppna_rivning(page):
    page.evaluate('''() => {
        if (typeof startRivning === 'function') { startRivning(); }
    }''')


def _vanta_steg(page, sel, timeout=15000):
    page.wait_for_selector(sel, state='attached', timeout=timeout)


def _valj_kommun(page, namn, prefix='eld'):
    page.select_option('#' + prefix + '-kommun', namn)
    time.sleep(1.2)


def _skriv(page, sel, varde):
    page.fill(sel, '')
    page.type(sel, varde, delay=30)


def _iphone(ctx_opts=None):
    opts = {'viewport': {'width': 390, 'height': 844},
            'device_scale_factor': 3,
            'is_mobile': True,
            'has_touch': True,
            'user_agent': ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like '
                           'Mac OS X) AppleWebKit/605.1.15 (KHTML, like '
                           'Gecko) Version/17.0 Mobile/15E148 Safari/604.1')}
    if ctx_opts:
        opts.update(ctx_opts)
    return opts


def _dator(ctx_opts=None):
    opts = {'viewport': {'width': 1280, 'height': 900}}
    if ctx_opts:
        opts.update(ctx_opts)
    return opts


def _text(page, sel):
    try:
        return page.inner_text(sel, timeout=3000).strip()
    except Exception:
        return ''


def _kor_iphone():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_iphone())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=10000)
        _oppna_eldstad(page)
        _vanta_steg(page, '#eldp1')
        _valj_kommun(page, 'T\u00e4by', 'eld')
        _skriv(page, '#eld-trakt', 'Lah\u00e4ll')
        _skriv(page, '#eld-nummer', '12,9')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg1_nummer_iphone.png'),
                        full_page=False)
        page.click('#eld-btn-sok')
        _vanta_steg(page, '#eldp2.active', timeout=60000)
        time.sleep(1.0)
        page.screenshot(path=os.path.join(UT, 'steg2_lahall_iphone.png'),
                        full_page=False)
        with open(os.path.join(UT, 'steg2_lahall_sammanfattning.txt'),
                  'w', encoding='utf-8') as fh:
            fh.write(_text(page, '#eld-fastighet-summary'))

        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=10000)
        _oppna_eldstad(page)
        _vanta_steg(page, '#eldp1')
        time.sleep(0.4)
        _valj_kommun(page, 'Danderyd', 'eld')
        _skriv(page, '#eld-trakt', 'Menja')
        _skriv(page, '#eld-nummer', '6')
        page.click('#eld-btn-sok')
        _vanta_steg(page, '#eldp2.active', timeout=60000)
        time.sleep(1.0)
        page.screenshot(path=os.path.join(UT, 'steg2_menja_iphone.png'),
                        full_page=False)
        with open(os.path.join(UT, 'steg2_menja_sammanfattning.txt'),
                  'w', encoding='utf-8') as fh:
            fh.write(_text(page, '#eld-fastighet-summary'))

        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=10000)
        _oppna_eldstad(page)
        _vanta_steg(page, '#eldp1')
        time.sleep(0.4)
        _valj_kommun(page, 'T\u00e4by', 'eld')
        _skriv(page, '#eld-trakt', 'Lah\u00e4ll')
        page.fill('#eld-nummer', '')
        page.click('#eld-btn-sok')
        time.sleep(0.6)
        page.screenshot(path=os.path.join(UT, 'fel_tomt_iphone.png'),
                        full_page=False)
        with open(os.path.join(UT, 'fel_tomt_text.txt'),
                  'w', encoding='utf-8') as fh:
            fh.write(_text(page, '#eld-nummer-hint'))

        _oppna_rivning(page)
        _vanta_steg(page, '#rv-kommun', timeout=15000)
        time.sleep(1.0)
        _valj_kommun(page, 'T\u00e4by', 'rv')
        _skriv(page, '#rv-trakt', 'Lah\u00e4ll')
        _skriv(page, '#rv-nummer', '12,9')
        time.sleep(0.4)
        page.screenshot(path=os.path.join(UT, 'steg1_rv_iphone.png'),
                        full_page=False)

        ctx.close()
        br.close()


def _kor_dator():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(**_dator())
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle', timeout=10000)
        _oppna_eldstad(page)
        _vanta_steg(page, '#eldp1')
        _valj_kommun(page, 'T\u00e4by', 'eld')
        _skriv(page, '#eld-trakt', 'Lah\u00e4ll')
        _skriv(page, '#eld-nummer', '12:9')
        time.sleep(0.3)
        page.click('#eld-btn-sok')
        _vanta_steg(page, '#eldp2.active', timeout=60000)
        time.sleep(1.0)
        page.screenshot(path=os.path.join(UT, 'steg2_dator.png'),
                        full_page=False)
        with open(os.path.join(UT, 'steg2_dator_sammanfattning.txt'),
                  'w', encoding='utf-8') as fh:
            fh.write(_text(page, '#eld-fastighet-summary'))
        ctx.close()
        br.close()


if __name__ == '__main__':
    _kor_iphone()
    _kor_dator()
    print('BILDER OK:', UT)
