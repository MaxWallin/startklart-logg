# -*- coding: utf-8 -*-
'''Session 353 — bilder till output/e2e_353/.

Kraver localhost:8000. Anvand chrome-channel.'''
import pathlib
import sys

from playwright.sync_api import sync_playwright


_URL = 'http://localhost:8000'
_OUT = pathlib.Path(__file__).resolve().parent
_IPHONE = {'width': 390, 'height': 844}


def _oppna(pw):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=_IPHONE)
    p = ctx.new_page()
    p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    p.wait_for_timeout(500)
    p.evaluate('() => { startEldstad(); }')
    p.wait_for_timeout(300)
    return br, p


def _steg1_eld(pw):
    br, p = _oppna(pw)
    try:
        p.select_option('#eld-kommun', value='T\u00e4by')
        p.fill('#eld-trakt', 'LAH\u00c4LL')
        p.focus('#eld-nummer')
        p.keyboard.type('12,9')
        p.wait_for_timeout(200)
        p.screenshot(path=str(_OUT / 'steg1_eld_iphone.png'), full_page=True)
    finally:
        br.close()


def _steg1_kolon(pw):
    br, p = _oppna(pw)
    try:
        p.focus('#eld-nummer')
        p.keyboard.type('3,68')
        p.wait_for_timeout(200)
        p.screenshot(path=str(_OUT / 'steg1_kolon_iphone.png'), full_page=True)
    finally:
        br.close()


def _rokkanal_kommer_snart(pw):
    br, p = _oppna(pw)
    try:
        p.evaluate('''() => {
            document.getElementById('eldp1').className = 'wiz-panel';
            document.getElementById('eldp2').className = 'wiz-panel active';
        }''')
        p.wait_for_timeout(200)
        p.evaluate('''() => {
            var el = document.querySelector(
                "input[name='rokkanal'][value='utanpaliggande']");
            if (el) el.scrollIntoView({block: 'center'});
        }''')
        p.wait_for_timeout(200)
        p.screenshot(path=str(_OUT / 'rokkanal_kommer_snart_iphone.png'),
                     full_page=False)
    finally:
        br.close()


def _steg2_0188(pw):
    br, p = _oppna(pw)
    try:
        p.evaluate('''() => {
            var kom = document.getElementById('eld-kommun');
            kom.value = 'Norrt\u00e4lje';
            eldFetchKommunkrav('0188');
            document.getElementById('eldp1').className = 'wiz-panel';
            document.getElementById('eldp2').className = 'wiz-panel active';
            eldKundflodeApplyFalt('0188');
            eldKundflodeApplyRegister(true, false, false, false);
        }''')
        p.wait_for_timeout(600)
        p.screenshot(path=str(_OUT / 'steg2_0188_iphone.png'), full_page=True)
    finally:
        br.close()


def _steg2_0160(pw):
    br, p = _oppna(pw)
    try:
        p.evaluate('''() => {
            var kom = document.getElementById('eld-kommun');
            kom.value = 'T\u00e4by';
            eldFetchKommunkrav('0160');
            document.getElementById('eldp1').className = 'wiz-panel';
            document.getElementById('eldp2').className = 'wiz-panel active';
            eldKundflodeApplyFalt('0160');
            eldKundflodeApplyRegister(true, false, false, false);
        }''')
        p.wait_for_timeout(600)
        p.screenshot(path=str(_OUT / 'steg2_0160_iphone.png'), full_page=True)
    finally:
        br.close()


def _steg3_zooma_ut(pw):
    br, p = _oppna(pw)
    try:
        p.evaluate('''() => {
            document.getElementById('eldp1').className = 'wiz-panel';
            document.getElementById('eldp3').className = 'wiz-panel active';
            var b = document.getElementById('eld-zoom-ut');
            if (b) b.classList.remove('hidden');
        }''')
        p.wait_for_timeout(300)
        p.evaluate('''() => {
            var b = document.getElementById('eld-zoom-ut');
            if (b) b.scrollIntoView({block: 'center'});
        }''')
        p.wait_for_timeout(200)
        p.screenshot(path=str(_OUT / 'steg3_zooma_ut_iphone.png'),
                     full_page=False)
    finally:
        br.close()


def main():
    with sync_playwright() as pw:
        _steg1_eld(pw)
        _steg1_kolon(pw)
        _rokkanal_kommer_snart(pw)
        _steg2_0188(pw)
        _steg2_0160(pw)
        _steg3_zooma_ut(pw)
    print('BILDER OK')


if __name__ == '__main__':
    sys.exit(main() or 0)
