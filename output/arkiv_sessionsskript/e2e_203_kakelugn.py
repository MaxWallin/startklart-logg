#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 203 IK extra: kor en kakelugn (EN 15250 utan vikt) och en vanlig
kamin (EN 13240 utan vikt) i produktion med rokkanal=befintlig och fil
uppladdad. Taby + LAHAELL 12:9. Produkt: Contura Allmoge 520 (kakelugn),
Contura 510 (kamin). Fil: en PDF ur tests/fixtures.'''
import os
import time
import json
import sys
from playwright.sync_api import sync_playwright

BASE = os.environ.get('E2E_BASE', 'https://startklart.ai')
ROT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROT, 'output', 'e2e_prod_203')
TEST_PDF = os.path.join(ROT, 'tests', 'fixtures', 'dop_pdfs',
                       '575850716ad5.pdf')


def _skarm(page, namn):
    sti = os.path.join(OUT, namn)
    page.screenshot(path=sti, full_page=True)
    print('SKARMBILD:', sti)


def _oppna_steg2(page, kommun_namn, trakt, block, enhet, kommun_kod):
    page.goto(BASE)
    page.wait_for_load_state('networkidle')
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', timeout=30000)
    with page.expect_response(
        lambda r: '/api/actions/kommunkrav/' + kommun_kod in r.url,
        timeout=30000):
        page.select_option('#eld-kommun', kommun_namn)
    page.fill('#eld-trakt', trakt)
    page.fill('#eld-block', block)
    page.fill('#eld-enhet', enhet)
    page.click('#eld-btn-sok')
    page.wait_for_selector('#eldp2.active', timeout=120000)
    time.sleep(2)


def _valj_contura(page, visningsnamn):
    page.wait_for_selector('#eld-brand-grid .brand-card', timeout=20000)
    page.evaluate(
        "() => { for (var c of document.querySelectorAll('#eld-brand-grid .brand-card')) "
        "{ if (c.textContent.trim() === 'Contura') { c.click(); return; } } }")
    page.wait_for_function(
        "() => document.getElementById('eld-mod-sel').options.length > 2",
        timeout=20000)
    time.sleep(1)
    page.evaluate('''(v) => {
        var sel = document.getElementById('eld-mod-sel');
        for (var i = 0; i < sel.options.length; i++) {
            if (sel.options[i].text.indexOf(v) !== -1 &&
                sel.options[i].value !== '') {
                sel.value = sel.options[i].value;
                sel.dispatchEvent(new Event('change', {bubbles: true}));
                return;
            }
        }
    }''', visningsnamn)
    time.sleep(1.5)


def _if_syn_fill(page, sel, val):
    syns = page.evaluate(
        '(function(){var e=document.querySelector(%r);'
        'if(!e)return false; var p=e.closest(".field,details");'
        'return !!(p && p.offsetParent!==null && e.offsetParent!==null);})()'
        % sel
    )
    if syns:
        page.fill(sel, val)


def _fyll_steg2_grund(page):
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    time.sleep(0.3)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.3)
    page.evaluate('''(function() {
        var btns = document.querySelectorAll('#eld-rokror-seg .seg-btn');
        for (var i = 0; i < btns.length; i++) {
            if (btns[i].dataset.value === '150') { btns[i].click(); return; }
        }
        if (btns.length > 0) btns[0].click();
    })()''')
    time.sleep(0.3)
    page.fill('#eld-montor-firma', 'Testfirma AB')
    _if_syn_fill(page, '#eld-montor-namn', 'Test Mont\u00f6r')
    _if_syn_fill(page, '#eld-montor-telefon', '070-000 00 00')
    _if_syn_fill(page, '#eld-montor-epost', 'info@startklart.ai')


def _kor(page, pfx, visningsnamn, med_kh_upload, med_full):
    _oppna_steg2(page, 'T\u00e4by', 'LAH\u00c4LL', '12', '9', '0160')
    _valj_contura(page, visningsnamn)
    _fyll_steg2_grund(page)
    time.sleep(1)
    page.evaluate(
        "var e = document.getElementById('eld-konstruktionshandling-sec'); "
        "if (e) e.scrollIntoView({block: 'center'});")
    time.sleep(0.5)
    _skarm(page, pfx + '_steg2.png')
    kh_visible = page.evaluate(
        "() => { var e = document.getElementById('eld-konstruktionshandling-sec');"
        " return e && getComputedStyle(e).display !== 'none'; }")
    hint = page.evaluate(
        "() => { var e = document.getElementById('eld-kh-hint');"
        " return e ? e.textContent.trim() : ''; }")
    print(pfx, 'KH_SYNS:', kh_visible)
    print(pfx, 'KH_HINT:', hint)
    if med_kh_upload:
        page.set_input_files('#eld-konstruktionshandling', TEST_PDF)
        time.sleep(0.3)
    if not med_full:
        return
    page.evaluate('eldGoToPlacering()')
    page.wait_for_selector('#eldp3.active', timeout=30000)
    time.sleep(2)
    cvs = page.query_selector('#eld-canvas')
    box = cvs.bounding_box()
    page.mouse.click(box['x']+box['width']/2, box['y']+box['height']/2)
    time.sleep(0.5)
    page.evaluate(
        "eldTakformSelect('sadeltak', document.querySelector("
        "\"#eld-takform-grid .takform-card[data-value='sadeltak']\"))"
    )
    time.sleep(0.3)
    page.evaluate('eldStep3Next()')
    page.wait_for_function(
        '''() => {
            var f = document.getElementById('eldp4f');
            var r = document.querySelector('.doc-item');
            if (f && f.classList.contains('active')) return 'fasad';
            if (r) return 'resultat';
            return false;
        }''', timeout=30000)
    pa_fasad = page.evaluate(
        "() => { var f = document.getElementById('eldp4f');"
        " return !!(f && f.classList.contains('active')); }")
    if pa_fasad:
        page.evaluate(
            "eldTakformSelect('sadeltak', document.querySelector("
            "\"#eld-takform-grid .takform-card[data-value='sadeltak']\"))"
        )
        time.sleep(0.5)
        page.evaluate("eldFasadVisaJustera('vagghojd')")
        page.fill('#eld-vagghojd-m', '2,7')
        page.evaluate("eldFasadVisaJustera('taklutning')")
        page.evaluate("eldTakValjVal('lutning')")
        page.fill('#eld-taklutning-grader', '27')
        page.evaluate("eldFasadVisaJustera('skorsten')")
        page.fill('#eld-skorsten-over-nock-m', '1,0')
        time.sleep(1)
        try:
            page.wait_for_function(
                "() => (document.getElementById('eld-fv-status').className||'')"
                ".indexOf('done') !== -1 || "
                "(document.getElementById('eld-fv-status').textContent||'')"
                ".indexOf('Fel') !== -1", timeout=30000)
        except Exception:
            page.evaluate(
                '(function(){if(typeof eldFasadForhandsvisa==="function")'
                'eldFasadForhandsvisa();})()')
            page.wait_for_function(
                "() => (document.getElementById('eld-fv-status').className||'')"
                ".indexOf('done') !== -1 || "
                "(document.getElementById('eld-fv-status').textContent||'')"
                ".indexOf('Fel') !== -1", timeout=90000)
        time.sleep(1.5)
        page.click('#eld-btn-fasad-next')
    page.wait_for_selector('.doc-item', timeout=300000)
    time.sleep(1)
    _skarm(page, pfx + '_resultat.png')
    page.evaluate(
        "document.getElementById('eldp4').scrollTo(0, "
        "document.getElementById('eldp4').scrollHeight)")
    time.sleep(0.5)
    _skarm(page, pfx + '_sista.png')
    text = page.evaluate(
        "() => (document.body.innerText || '').slice(0, 10000)")
    with open(os.path.join(OUT, pfx + '_resultat_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(text)


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        bro = p.chromium.launch(channel='chrome')
        ctx = bro.new_context(viewport={'width': 1200, 'height': 900})
        page = ctx.new_page()

        kor_full = os.environ.get('KAKELUGN_FULL') == '1'
        _kor(page, 'kakelugn', 'Allmoge 520', True, kor_full)
        _kor(page, 'kamin', '510', False, False)

        bro.close()


if __name__ == '__main__':
    main()
