# -*- coding: utf-8 -*-
'''Skarmbild av steg 1 efter vald byggnad vid 390 px.'''
import json
import pathlib

from playwright.sync_api import sync_playwright


SVAR = {
    'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
    'kommunnamn': 'Taby', 'area_kvm': 1000.0,
    'center': [59.4, 18.0],
    'bbox_wgs': [17.999, 59.399, 18.001, 59.401],
    'coords': [[59.399, 17.999], [59.399, 18.001],
               [59.401, 18.001], [59.401, 17.999],
               [59.399, 17.999]],
    'byggnader': [
        {'coords': [[59.3998, 17.9998], [59.3998, 18.0002],
                    [59.4002, 18.0002], [59.4002, 17.9998],
                    [59.3998, 17.9998]],
         'andamal': 'Bostad;Smahus friliggande',
         'on_property': True, 'area_kvm': 142.0,
         'center': [59.4, 18.0],
         'coords_sweref': [[1, 1], [2, 1], [2, 2], [1, 2], [1, 1]],
         'narmaste_bostad_m': 13.8},
    ],
    'byggnader_on_property': 1,
}


MOCK_L = r'''
window.L = {
  latLngBounds: function(a){ return { _a: a,
    getCenter: function(){ return [(a[0][0]+a[1][0])/2,
      (a[0][1]+a[1][1])/2]; } }; },
  map: function(id){
    var el = document.getElementById(id);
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
  polygon: function(){ return {
    addTo: function(){ return this; },
    getBounds: function(){ return { pad: function(){ return {}; } }; },
    setStyle: function(){ return this; },
    on: function(){ return this; } }; },
  imageOverlay: function(){ return { addTo: function(){} }; },
  circleMarker: function(){ return { addTo: function(){return this;},
    bindTooltip: function(){return this;} }; },
  tileLayer: function(){ return { addTo: function(){} }; }
};
'''


def kor():
    out = pathlib.Path('output/korningar/647/steg1.png')
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 390, 'height': 900})
        p = ctx.new_page()
        p.add_init_script(MOCK_L)
        p.route('**/api/mejl/status', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': False, 'kundflode': True})))
        p.route('**/unpkg.com/**', lambda r: r.abort())
        p.route('**/tile.openstreetmap.org/**', lambda r: r.abort())
        p.route('**/fastighet/search', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps(SVAR)))
        p.route('**/ortofoto*', lambda r: r.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'image': '/static/favicon.ico',
                             'bounds': [[59.399, 17.999],
                                        [59.401, 18.001]]})))
        p.goto('http://localhost:8000', wait_until='domcontentloaded',
               timeout=60000)
        p.wait_for_function('window._KUNDFLODE === true', timeout=5000)
        p.evaluate(
            "document.getElementById('view-cats').classList.add('hidden');"
            "document.getElementById('view-actions').classList.remove('hidden');"
            "var ve=document.getElementById('view-eldstad');"
            "if (ve) { ve.classList.remove('hidden'); ve.style.display=''; }"
            "startEldstad();"
            "document.getElementById('eld-kommun').value = 'T\u00e4by';"
            "document.getElementById('eld-trakt').value = 'LAHALL';"
            "document.getElementById('eld-block').value = '12';"
            "document.getElementById('eld-enhet').value = '9';"
            "eldSearch();"
        )
        p.wait_for_function(
            "() => document.getElementById('eld-sel-sub')"
            " && document.getElementById('eld-sel-sub').textContent.length > 1",
            timeout=10000)
        p.evaluate(
            "var e=document.getElementById('eld-sel-bya-hint');"
            "if (e) e.style.display='';")
        p.wait_for_timeout(400)
        card = p.query_selector('#eld-sel-bldg-card')
        if card:
            card.screenshot(path=str(out))
        else:
            p.screenshot(path=str(out), full_page=False)
        sub = p.evaluate(
            "() => document.getElementById('eld-sel-sub').textContent")
        hint = p.evaluate(
            "() => document.getElementById('eld-sel-bya-hint').textContent")
        br.close()
        print('SUB:', sub)
        print('HINT:', hint)


if __name__ == '__main__':
    kor()
