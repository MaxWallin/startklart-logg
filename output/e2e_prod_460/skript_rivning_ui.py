'''Playwright-skript for rivningsflodet i produktion:
- Med vald byggnad: bedomning med byggnadsarea ur vald byggnad + PBL 9 kap.
- Utan vald byggnad: banner/tomt falt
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


def _start_rivning(page):
    page.evaluate('startRivning()')
    page.wait_for_selector('#wp1.active', timeout=15000)
    time.sleep(0.5)


def _sok_fastighet(page, trakt, nummer, kommunkod):
    namn = page.evaluate(
        '(function(){var k=(typeof KOMMUNER!=="undefined")?'
        'KOMMUNER.find(function(x){return x.kod===%r;}):null;'
        'return k?k.namn:null;})()' % kommunkod
    )
    page.select_option('#rv-kommun', namn)
    page.fill('#rv-trakt', trakt)
    page.fill('#rv-nummer', nummer)
    page.evaluate('nummerKoppla("rv")')
    page.click('#btn-sok')
    page.wait_for_selector('#wp2.active', timeout=60000)
    time.sleep(2.0)


def _valj_forsta_byggnad_pa_fastighet(page):
    valt = page.evaluate('''(function(){
      if(!rvData || !rvData.byggnader) return null;
      var onProp = rvData.byggnader
        .map(function(b,i){return {b:b,i:i};})
        .filter(function(x){return x.b.on_property;});
      if(onProp.length===0) return null;
      onProp.sort(function(a,b){return (b.b.area_kvm||0)-(a.b.area_kvm||0);});
      var x = onProp[0];
      var poly = (rvLayers && rvLayers.bldgs && rvLayers.bldgs[x.i]) || null;
      selectBuilding(x.b, x.i, poly);
      return {area: x.b.area_kvm, idx: x.i};
    })()''')
    return valt


def _till_bedomning(page):
    page.evaluate('wizStep(3)')
    page.wait_for_selector('#wp3.active', timeout=10000)
    time.sleep(1.0)


def _las_banner(page):
    return page.evaluate('''(function(){
      var b = document.getElementById('result-banner');
      if(!b) return null;
      var r = b.querySelector('.result-banner');
      var t = b.querySelector('.rb-title');
      var rn = b.querySelector('.rb-reason');
      return {
        cls: r?r.className:'',
        title: t?t.textContent:'',
        reason: rn?rn.textContent:'',
        area_val: document.getElementById('rv-area').value,
        area_ph: document.getElementById('rv-area').placeholder,
        area_required: !!document.getElementById('rv-area').required,
      };
    })()''')


def _bild(page, filnamn):
    e2e_prod._losa_header(page)
    page.screenshot(path=os.path.join(UT, filnamn), full_page=True)


def _kor():
    with sync_playwright() as pw:
        br = pw.chromium.launch(
            headless=True, channel='chrome', args=['--no-proxy-server']
        )
        ctx = br.new_context(viewport={'width': 1440, 'height': 1100})
        page = ctx.new_page()
        satt_pilotcookie(page, BAS)
        page.goto(BAS, wait_until='domcontentloaded')
        page.wait_for_load_state('networkidle')

        _start_rivning(page)
        _sok_fastighet(page, 'LAH\u00c4LL', '12:9', '0160')
        valt = _valj_forsta_byggnad_pa_fastighet(page)
        print('byggnad_vald=%r' % valt)
        _till_bedomning(page)
        banner = _las_banner(page)
        print('banner_med_byggnad=%r' % banner)
        _bild(page, 'rivning_bedomning.png')

        page.evaluate('wizStep(1)')
        page.wait_for_selector('#wp1.active', timeout=15000)
        time.sleep(0.3)
        _sok_fastighet(page, 'LAH\u00c4LL', '12:9', '0160')
        page.evaluate(
            '(function(){selectedBldg=null;'
            'document.getElementById("btn-map-next").disabled=true;'
            'document.getElementById("selected-bldg-card").classList.remove("show");'
            'document.getElementById("rv-area").value="";})()'
        )
        page.evaluate('wizStep(3)')
        page.wait_for_selector('#wp3.active', timeout=15000)
        time.sleep(1.0)
        page.evaluate('renderBedomning()')
        time.sleep(1.0)
        banner2 = _las_banner(page)
        print('banner_utan_byggnad=%r' % banner2)
        _bild(page, 'rivning_utan_byggnad.png')
        ctx.close()
        br.close()


if __name__ == '__main__':
    _kor()
