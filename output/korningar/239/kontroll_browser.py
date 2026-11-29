# -*- coding: utf-8 -*-
'''Session 239: webblaskontroll av material-steget efter rattningar.

Danderyd 0162 MENJA 6 + Osterakern 0117 MARGRETELUND 13:4.
Skarmbilder (material desktop + mobil + Osteraker) + jamfor-bild med eldstadens
steg 2 (valrutor). Zip-innehall listas. Allt sparas i output/korningar/239/.
'''
import json
import os
import time

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
OUT = os.path.join(os.path.dirname(__file__))


def _init_js():
    return '''
        window.L = {
            map: function(){ var el = document.getElementById('rv-map');
                if (el) el.classList.add('leaflet-container');
                return {setView: function(){return this;},
                        invalidateSize: function(){},
                        fitBounds: function(){},
                        setMinZoom: function(){}, setMaxBounds: function(){},
                        getBoundsZoom: function(){return 18;},
                        addLayer: function(){}}; },
            control: {zoom: function(){ return {addTo: function(){}}; }},
            polygon: function(){ return {addTo: function(){return this;},
                getBounds: function(){return {pad: function(){return {};},
                    getCenter: function(){return [0,0];}};},
                on: function(){return this;}, setStyle: function(){}}; },
            imageOverlay: function(){ return {addTo: function(){}}; },
            circleMarker: function(){ return {addTo: function(){return this;},
                bindTooltip: function(){return this;}}; },
            tileLayer: function(){ return {addTo: function(){}}; },
        };
    '''


def _menja_svar():
    return {
        'trakt': 'MENJA', 'block': '6', 'enhet': '',
        'kommunnamn': 'Danderyd', 'area_kvm': 1500.0,
        'center': [59.4005, 18.0300],
        'bbox_wgs': [18.0290, 59.4000, 18.0310, 59.4010],
        'coords': [[59.4000, 18.0290], [59.4000, 18.0310],
                   [59.4010, 18.0310], [59.4010, 18.0290],
                   [59.4000, 18.0290]],
        'byggnader': [{
            'coords': [[59.4003, 18.0295], [59.4003, 18.0298],
                       [59.4006, 18.0298], [59.4006, 18.0295],
                       [59.4003, 18.0295]],
            'andamal': 'Komplementbyggnad',
            'on_property': True, 'area_kvm': 45.0,
            'center': [59.40045, 18.02965],
            'coords_sweref': [[1, 1], [2, 1], [2, 2], [1, 2], [1, 1]],
            'narmaste_bostad_m': None,
        }],
        'byggnader_on_property': 1,
    }


def _margretelund_svar():
    s = _menja_svar()
    s.update({'trakt': 'MARGRETELUND', 'block': '13', 'enhet': '4',
              'kommunnamn': 'Osteraker'})
    return s


def _oppna_material(p, kommun, trakt, block, enhet, svar):
    p.route('**/fastighet/search', lambda r: r.fulfill(
        status=200, content_type='application/json', body=json.dumps(svar)))
    p.add_init_script(_init_js())
    p.goto(URL, wait_until='domcontentloaded', timeout=60000)
    time.sleep(1.0)
    p.evaluate('''(a) => {
        startRivning();
        document.getElementById('rv-kommun').value = a.kommun;
        document.getElementById('rv-trakt').value = a.trakt;
        document.getElementById('rv-block').value = a.block;
        document.getElementById('rv-enhet').value = a.enhet;
        rvSearch();
    }''', {'kommun': kommun, 'trakt': trakt, 'block': block, 'enhet': enhet})
    p.wait_for_selector('#wp2.active', timeout=10000)
    p.evaluate('''() => {
        selectedBldg = { lat: 59.40045, lon: 18.02965, idx: 0 };
        wizStep(3);
    }''')
    p.wait_for_selector('#wp3.active', timeout=5000)
    p.evaluate('''() => {
        document.getElementById('rv-plan').checked = false;
        renderBedomning();
        rvStartMaterial();
    }''')
    p.wait_for_selector('#wpm.active', timeout=5000)
    time.sleep(0.4)


def _fyll_svar(p):
    p.evaluate('''() => {
        var s = document.querySelector('#mat-seg-asbest .seg-btn[data-value="Ja"]');
        s.click();
        document.getElementById('mat-plats-asbest').value = 'Eternitplattor p\u00e5 fasad';
        document.querySelector('#mat-seg-bly .seg-btn[data-value="Vet ej"]').click();
        var others = ['pcb','kvicksilver','koldmedier','impregnerat_tra',
                      'tjarpapp','elektronik','oljetank','ovrigt'];
        others.forEach(function(k){
            document.querySelector('#mat-seg-' + k + ' .seg-btn[data-value="Nej"]').click();
        });
        document.getElementById('rv-aterbruk').value = 'Takpannor s\u00e4ljs';
    }''')


def skarmbild(w, h, suffix, svar, kommun, trakt, block, enhet):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', headless=True)
        ctx = browser.new_context(viewport={'width': w, 'height': h})
        p = ctx.new_page()
        _oppna_material(p, kommun, trakt, block, enhet, svar)
        _fyll_svar(p)
        png = os.path.join(OUT, 'material_' + suffix + '.png')
        p.screenshot(path=png, full_page=True)
        browser.close()
        return png


def eldstad_steg2(w, h):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', headless=True)
        ctx = browser.new_context(viewport={'width': w, 'height': h})
        p = ctx.new_page()
        p.add_init_script(_init_js())
        p.goto(URL, wait_until='domcontentloaded', timeout=60000)
        time.sleep(0.8)
        p.evaluate('''() => { startEldstad(); eldWizStep(2); }''')
        time.sleep(0.6)
        png = os.path.join(OUT, 'eldstad_steg2_desktop.png')
        p.screenshot(path=png, full_page=True)
        browser.close()
        return png


def main():
    print('Material desktop (MENJA):', skarmbild(1280, 900, 'desktop',
        _menja_svar(), 'Danderyd', 'MENJA', '6', ''))
    print('Material mobil (MENJA):', skarmbild(390, 844, 'mobil',
        _menja_svar(), 'Danderyd', 'MENJA', '6', ''))
    print('Material desktop (MARGRETELUND):', skarmbild(1280, 900, 'margretelund_desktop',
        _margretelund_svar(), 'Osteraker', 'MARGRETELUND', '13', '4'))
    print('Eldstad steg 2:', eldstad_steg2(1280, 900))


if __name__ == '__main__':
    main()
