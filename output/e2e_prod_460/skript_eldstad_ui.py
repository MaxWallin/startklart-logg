'''Playwright-skript for eldstadsflodet i produktion.
Anvander e2e_prod._fyll_eldstad genom steg 1-3, oppnar fasadsteget och
tar bilder av reglagen samt detaljrutan.
Ingen kod andras. TLS-verifiering stangs aldrig av.
'''
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright
import e2e_prod
from pw_prod import satt_pilotcookie

BAS = 'https://startklart.ai'
UT = os.path.join(HAR, 'extra')
os.makedirs(UT, exist_ok=True)


def _till_steg2(page, rokkanal):
    '''Fyll steg 1, oppna steg 2, valj produkt + rokkanal + montor.'''
    page.evaluate('startEldstad()')
    e2e_prod._wait(page, '#eldp1')
    e2e_prod._valj_kommun(page, '0160')
    page.fill('#eld-trakt', 'LAH\u00c4LL')
    page.fill('#eld-nummer', '12:9')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
        timeout=60000)
    time.sleep(1)
    page.evaluate('''(function(){
        var onProp = (eldData.byggnader || [])
            .map(function(b, i) { return {b: b, i: i}; })
            .filter(function(x) { return x.b.on_property; });
        onProp.sort(function(a, b) { return (b.b.area_kvm || 0) - (a.b.area_kvm || 0); });
        if (onProp.length === 0) return;
        var layers = eldMapLayers || {bldgs: []};
        var poly = (layers.bldgs && layers.bldgs[onProp[0].i]) || null;
        _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i, poly);
    })()''')
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('#eld-steg1-nasta')
    e2e_prod._wait(page, '#eldp2', timeout=60000)
    time.sleep(2)
    e2e_prod._valj_contura_i8(page)
    time.sleep(1)
    page.click('[name="rokkanal"][value="%s"]' % rokkanal)
    time.sleep(0.3)
    page.evaluate('''(function() {
        var btns = document.querySelectorAll('#eld-rokror-seg .seg-btn');
        for (var i = 0; i < btns.length; i++) {
            if (btns[i].dataset.value === '150') { btns[i].click(); return; }
        }
    })()''')
    time.sleep(0.3)
    page.fill('#eld-montor-firma', 'Testfirma AB')
    e2e_prod._if_syn_fill(page, '#eld-montor-namn', 'Test Testsson')
    e2e_prod._if_syn_fill(page, '#eld-montor-telefon', '070-000 00 00')
    e2e_prod._if_syn_fill(page, '#eld-montor-epost', 'info@startklart.ai')
    e2e_prod._valj_select_om_syns(page, 'eld-barande-konstruktion', 'betongplatta')
    e2e_prod._valj_select_om_syns(page, 'eld-forbranningsluft', 'rumsluft')
    time.sleep(0.3)


def _till_fasadsteget_fran_steg2(page):
    page.evaluate('eldGoToPlacering()')
    e2e_prod._wait(page, '#eldp3', timeout=15000)
    time.sleep(1)
    e2e_prod._klicka_canvas(page)
    page.evaluate(
        '(a) => {if(typeof eldZonerSvar!=="undefined"){'
        'eldZonerSvar={innervagg_finns:"nej", sidor:[], brannbar:""};'
        'if(typeof eldZonerRender==="function")eldZonerRender();}}', {}
    )
    page.evaluate('eldStep3Next()')
    page.wait_for_selector('#eldp4f.active', timeout=15000)
    time.sleep(0.8)


def _stegmatare_aktiv(page):
    return page.evaluate(
        '(function(){var ak=document.querySelector(".wp-label.active");'
        'return ak?ak.textContent.trim():"";})()'
    )


def _bild(page, filnamn):
    e2e_prod._losa_header(page)
    page.screenshot(path=os.path.join(UT, filnamn), full_page=True)


def _kor():
    with sync_playwright() as pw:
        br = pw.chromium.launch(
            headless=True, channel='chrome', args=['--no-proxy-server']
        )

        ctx_d = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx_d.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle')

        _till_steg2(page, 'invandig')
        _till_fasadsteget_fran_steg2(page)
        print('stegmatare_dator_fasad=%r' % _stegmatare_aktiv(page))

        page.evaluate(
            '(function(){var a=document.getElementById("eld-skorsten-justera-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.4)
        v0 = page.evaluate(
            'document.getElementById("eld-skorsten-over-nock-m").value'
        )
        print('skorsten_default_dator=%r' % v0)
        _bild(page, 'steg3_reglage_dator_1440.png')

        page.evaluate(
            '(function(v){var t=document.getElementById("eld-skorsten-over-nock-m");'
            't.value=v;t.dispatchEvent(new Event("input"));'
            't.dispatchEvent(new Event("blur"));})("1,5")'
        )
        time.sleep(0.5)
        v1 = page.evaluate(
            'document.getElementById("eld-skorsten-over-nock-m").value'
        )
        print('skorsten_efter_1,5_dator=%r' % v1)
        _bild(page, 'steg3_reglage_dator_1440_15.png')

        page.evaluate(
            '(function(v){var t=document.getElementById("eld-skorsten-over-nock-m");'
            't.value=v;t.dispatchEvent(new Event("input"));'
            't.dispatchEvent(new Event("blur"));})("1,0")'
        )
        time.sleep(0.3)

        page.evaluate(
            '(function(){var a=document.getElementById("eld-fasad-bransch-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.5)
        _bild(page, 'detaljruta_dator_1440.png')
        ctx_d.close()

        ctx_i = br.new_context(
            viewport={'width': 390, 'height': 844},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True,
            user_agent=(
                'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) '
                'AppleWebKit/605.1.15 (KHTML, like Gecko) '
                'Version/17.0 Mobile/15E148 Safari/604.1'
            ),
        )
        page = ctx_i.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle')

        _till_steg2(page, 'invandig')
        _till_fasadsteget_fran_steg2(page)
        print('stegmatare_iph_fasad=%r' % _stegmatare_aktiv(page))

        page.evaluate(
            '(function(){var a=document.getElementById("eld-skorsten-justera-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.4)
        v_i = page.evaluate(
            'document.getElementById("eld-skorsten-over-nock-m").value'
        )
        print('skorsten_default_iph=%r' % v_i)
        _bild(page, 'steg3_reglage_iphone.png')

        page.evaluate(
            '(function(){var a=document.getElementById("eld-fasad-bransch-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.5)
        _bild(page, 'detaljruta_iphone.png')

        page.evaluate(
            '(function(){var a=document.getElementById("eld-fasad-bransch-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.3)

        page.click('[name="rokkanal"][value="befintlig"]')
        time.sleep(0.5)
        page.evaluate(
            '(function(){var a=document.getElementById("eld-befintlig-justera-lank");'
            'if(a)a.click();})()'
        )
        time.sleep(0.5)
        v_b = page.evaluate(
            '(function(){var e=document.getElementById("eld-befintlig-hojd-m");'
            'return e?e.value:null;})()'
        )
        print('befintlig_default_iph=%r' % v_b)
        _bild(page, 'steg3_befintlig_iphone.png')

        ctx_i.close()
        br.close()


if __name__ == '__main__':
    _kor()
