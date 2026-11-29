# -*- coding: utf-8 -*-
'''Session 354 - bilder till output/e2e_354/.

Kraver localhost:8000. Anvand chrome-channel.'''
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright


_URL = 'http://localhost:8000'
_OUT = pathlib.Path(__file__).resolve().parent
_IPHONE = {'width': 390, 'height': 844}
_DATOR = {'width': 1280, 'height': 900}


_MOCK_L = r'''
window.L = {
  latLngBounds: function(a){ return { _a: a, getCenter: function(){
    return [(a[0][0]+a[1][0])/2, (a[0][1]+a[1][1])/2]; } }; },
  map: function(id){ var el = document.getElementById(id);
    if (el) el.classList.add('leaflet-container');
    return {
      setView: function(){ return this; },
      invalidateSize: function(){},
      fitBounds: function(){ return this; },
      addLayer: function(){}, removeLayer: function(){}, on: function(){},
      setMinZoom: function(){}, setMaxBounds: function(){},
      getBoundsZoom: function(){ return 15; }
    };
  },
  control: { zoom: function(){ return { addTo: function(){} }; } },
  polygon: function(){ return { addTo: function(){ return this; },
    getBounds: function(){ return { pad: function(){ return {}; } }; },
    setStyle: function(){ return this; }, on: function(){ return this; } }; },
  imageOverlay: function(){ return { addTo: function(){}, on: function(){} }; },
  circleMarker: function(){ return { addTo: function(){return this;},
    bindTooltip: function(){return this;} }; },
  tileLayer: function(){ return { addTo: function(){} }; }
};
'''


_MOCK_SVAR = {
    'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
    'kommunnamn': 'Taby', 'area_kvm': 2000.0,
    'center': [59.49, 18.03],
    'kartbakgrund': 'gra',
    'coords': [[59.489, 18.028], [59.489, 18.032],
               [59.492, 18.032], [59.492, 18.028],
               [59.489, 18.028]],
    'byggnader': [
        {'coords': [[59.4902, 18.0295], [59.4902, 18.0305],
                    [59.4912, 18.0305], [59.4912, 18.0295],
                    [59.4902, 18.0295]],
         'andamal': 'Bostad;Smahus friliggande',
         'on_property': True, 'area_kvm': 129.0,
         'center': [59.4907, 18.03],
         'coords_sweref': [[1, 1], [10, 1], [10, 10], [1, 10], [1, 1]],
         'inner_coords_sweref': [[2, 2], [9, 2], [9, 9], [2, 9], [2, 2]]},
        {'coords': [[59.4895, 18.0285], [59.4895, 18.029],
                    [59.49, 18.029], [59.49, 18.0285],
                    [59.4895, 18.0285]],
         'andamal': 'Komplementbyggnad', 'on_property': True,
         'area_kvm': 39.0, 'center': [59.4898, 18.0288],
         'coords_sweref': [[1, 1], [5, 1], [5, 5], [1, 5], [1, 1]]},
    ],
    'byggnader_on_property': 2,
}


def _oppna(pw, vp):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=vp)
    p = ctx.new_page()
    p.add_init_script(_MOCK_L)
    p.route('**/unpkg.com/**', lambda r: r.abort())
    p.route('**/fastighet/search', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps(_MOCK_SVAR)))
    p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    p.wait_for_timeout(500)
    p.evaluate('() => { startEldstad(); }')
    p.wait_for_timeout(300)
    return br, p


def _fyll_sok(p, trakt='LAHALL', nummer='12:9'):
    p.evaluate('''(d) => {
        var ks = document.getElementById('eld-kommun');
        KOMMUN_KOD['TEST'] = '0160';
        ks.innerHTML = '<option>TEST</option>';
        ks.value = 'TEST';
        document.getElementById('eld-trakt').value = d.trakt;
        document.getElementById('eld-nummer').value = d.nummer;
        document.getElementById('eld-block').value = '12';
        document.getElementById('eld-enhet').value = '9';
    }''', {'trakt': trakt, 'nummer': nummer})


def _steg1_fore_sok(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        p.wait_for_timeout(200)
        p.screenshot(path=str(_OUT / 'steg1_fore_sok_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _steg1_karta_iphone(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        _fyll_sok(p)
        p.evaluate('() => { eldSearch(); }')
        p.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
            timeout=15000)
        p.wait_for_timeout(600)
        p.evaluate('''() => {
            var b = eldData.byggnader[0];
            _bkSelect(_BK_ELD_CFG, b, 0, (eldMapLayers.bldgs || [])[0] || null);
            var card = document.getElementById('eld-sel-bldg-card');
            if (card && card.scrollIntoView) card.scrollIntoView({block: 'center'});
        }''')
        p.wait_for_timeout(400)
        p.screenshot(path=str(_OUT / 'steg1_karta_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _steg1_karta_dator(pw):
    br, p = _oppna(pw, _DATOR)
    try:
        _fyll_sok(p)
        p.evaluate('() => { eldSearch(); }')
        p.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
            timeout=15000)
        p.wait_for_timeout(600)
        p.evaluate('''() => {
            var b = eldData.byggnader[0];
            _bkSelect(_BK_ELD_CFG, b, 0, (eldMapLayers.bldgs || [])[0] || null);
        }''')
        p.wait_for_timeout(400)
        p.screenshot(path=str(_OUT / 'steg1_karta_dator.png'),
                     full_page=True)
    finally:
        br.close()


def _steg1_fel_ingen_byggnad(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        _fyll_sok(p)
        p.evaluate('() => { eldSearch(); }')
        p.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
            timeout=15000)
        p.wait_for_timeout(400)
        p.evaluate('() => { eldSelectedBldg = null; }')
        p.click('#eld-steg1-nasta')
        p.wait_for_timeout(300)
        p.evaluate('''() => {
            var err = document.getElementById('eld-byggval-err');
            if (err && err.scrollIntoView) err.scrollIntoView({block: 'center'});
        }''')
        p.wait_for_timeout(200)
        p.screenshot(path=str(_OUT / 'steg1_fel_ingen_byggnad_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _steg3_iphone(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        _fyll_sok(p)
        p.evaluate('() => { eldSearch(); }')
        p.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
            timeout=15000)
        p.evaluate('''() => {
            var b = eldData.byggnader[0];
            _bkSelect(_BK_ELD_CFG, b, 0, (eldMapLayers.bldgs || [])[0] || null);
            document.getElementById('eldp1').className = 'wiz-panel';
            document.getElementById('eldp3').className = 'wiz-panel active';
            eldInitCanvas();
        }''')
        p.wait_for_timeout(500)
        p.screenshot(path=str(_OUT / 'steg3_iphone.png'), full_page=True)
    finally:
        br.close()


def _rokkanal_badge(pw):
    br, p = _oppna(pw, _IPHONE)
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
        p.screenshot(path=str(_OUT / 'rokkanal_badge_iphone.png'),
                     full_page=False)
    finally:
        br.close()


def _rivning_steg2(pw):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=_IPHONE)
    p = ctx.new_page()
    try:
        p.add_init_script(_MOCK_L)
        p.route('**/unpkg.com/**', lambda r: r.abort())
        rv_svar = dict(_MOCK_SVAR)
        rv_svar['trakt'] = 'MENJA'
        rv_svar['block'] = '6'
        rv_svar['enhet'] = ''
        p.route('**/fastighet/search', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps(rv_svar)))
        p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
        p.wait_for_timeout(500)
        p.evaluate('''() => {
            startRivning();
            var ks = document.getElementById('rv-kommun');
            KOMMUN_KOD['TEST'] = '0381';
            ks.innerHTML = '<option>TEST</option>';
            ks.value = 'TEST';
            document.getElementById('rv-trakt').value = 'MENJA';
            document.getElementById('rv-block').value = '6';
            document.getElementById('rv-enhet').value = '';
            rvSearch();
        }''')
        p.wait_for_selector('#wp2.active', timeout=15000)
        p.wait_for_timeout(500)
        p.screenshot(path=str(_OUT / 'rivning_steg2_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def main():
    with sync_playwright() as pw:
        _steg1_fore_sok(pw)
        _steg1_karta_iphone(pw)
        _steg1_karta_dator(pw)
        _steg1_fel_ingen_byggnad(pw)
        _steg3_iphone(pw)
        _rokkanal_badge(pw)
        _rivning_steg2(pw)
    print('BILDER OK')


if __name__ == '__main__':
    sys.exit(main() or 0)
