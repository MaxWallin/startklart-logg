# -*- coding: utf-8 -*-
'''Session 237: webblaskontroll av material-steget.

Danderyd 0162 MENJA 6. Asbest Ja (Eternitplattor pa fasad), Bly Vet ej,
ovriga Nej, aterbruk "Takpannor saljs". Skarmbild desktop + mobil + PDF sida 1.
'''
import os
import sys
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
                        addLayer: function(){}}; },
            control: {zoom: function(){ return {addTo: function(){}}; }},
            polygon: function(){ return {addTo: function(){return this;},
                getBounds: function(){return {pad: function(){return {};}};},
                on: function(){return this;}, setStyle: function(){}}; },
            imageOverlay: function(){ return {addTo: function(){}}; },
            circleMarker: function(){ return {addTo: function(){return this;},
                bindTooltip: function(){return this;}}; },
            tileLayer: function(){ return {addTo: function(){}}; },
        };
    '''


def _fastighet_svar():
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


def kor_viewport(w, h, suffix):
    pdf_path = None
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', headless=True)
        ctx = browser.new_context(viewport={'width': w, 'height': h})
        p = ctx.new_page()
        import json
        p.route('**/fastighet/search', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps(_fastighet_svar())))
        p.add_init_script(_init_js())
        p.goto(URL, wait_until='domcontentloaded', timeout=60000)
        time.sleep(1.5)
        p.evaluate('''() => {
            startRivning();
            document.getElementById('rv-kommun').value = 'Danderyd';
            document.getElementById('rv-trakt').value = 'MENJA';
            document.getElementById('rv-block').value = '6';
            document.getElementById('rv-enhet').value = '';
            rvSearch();
        }''')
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
        p.evaluate('''() => {
            document.querySelector('input[name="mat-asbest"][value="Ja"]').click();
            document.getElementById('mat-plats-asbest').value = 'Eternitplattor p\u00e5 fasad';
            document.querySelector('input[name="mat-bly"][value="Vet ej"]').click();
            var others = ['pcb','kvicksilver','koldmedier','impregnerat_tra',
                          'tjarpapp','elektronik','oljetank','ovrigt'];
            others.forEach(function(k){
                document.querySelector('input[name="mat-' + k + '"][value="Nej"]').click();
            });
            document.getElementById('rv-aterbruk').value = 'Takpannor s\u00e4ljs';
        }''')
        png = os.path.join(OUT, 'material_' + suffix + '.png')
        p.screenshot(path=png, full_page=True)
        browser.close()
        return png


def main():
    print('Desktop:', kor_viewport(1280, 900, 'desktop'))
    print('Mobil:', kor_viewport(390, 844, 'mobil'))


if __name__ == '__main__':
    main()
