# -*- coding: utf-8 -*-
'''Session 355 - bilder till output/e2e_355/.

Kraver localhost:8000. Anvand chrome-channel. Mockar Leaflet (ingen natverk).'''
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
         'coords_sweref': [[0, 0], [12, 0], [12, 9], [0, 9], [0, 0]],
         'inner_coords_sweref': [[0.3, 0.3], [11.7, 0.3],
                                 [11.7, 8.7], [0.3, 8.7], [0.3, 0.3]]},
    ],
    'byggnader_on_property': 1,
}


def _oppna(pw, vp):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport=vp)
    p = ctx.new_page()
    p.add_init_script(_MOCK_L)
    p.route('**/unpkg.com/**', lambda r: r.abort())
    p.route('**/api/mejl/status', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.route('**/fastighet/search', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps(_MOCK_SVAR)))
    p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    p.wait_for_timeout(400)
    p.evaluate('() => { _KUNDFLODE = true; startEldstad(); }')
    p.wait_for_timeout(200)
    return br, p


def _fyll_sok(p):
    p.evaluate('''() => {
        var ks = document.getElementById('eld-kommun');
        KOMMUN_KOD['TEST'] = '0160';
        ks.innerHTML = '<option>TEST</option>';
        ks.value = 'TEST';
        document.getElementById('eld-trakt').value = 'LAHALL';
        document.getElementById('eld-nummer').value = '12:9';
        document.getElementById('eld-block').value = '12';
        document.getElementById('eld-enhet').value = '9';
    }''')


def _oppna_steg3(p, placement=(6.0, 4.5), viewport_w=1280):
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
        eldInitCanvas(0);
    }''')
    p.wait_for_timeout(300)
    p.evaluate('(pos) => { eldPlacement = { x: pos.x, y: pos.y };'
               ' eldRiktningGrad = null; eldRiktningManual = false;'
               ' eldZonerSvar = {}; eldDrawCanvas(); eldZonerRender(); }',
               {'x': placement[0], 'y': placement[1]})
    p.wait_for_timeout(200)


def _steg1_kort_iphone(pw):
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
            var card = document.getElementById('eld-sel-bldg-card');
            if (card && card.scrollIntoView) card.scrollIntoView({block: 'center'});
        }''')
        p.wait_for_timeout(300)
        p.screenshot(path=str(_OUT / 'steg1_kort_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _steg3_pilar_dator(pw):
    br, p = _oppna(pw, _DATOR)
    try:
        _oppna_steg3(p, placement=(6.0, 4.5))
        p.screenshot(path=str(_OUT / 'steg3_pilar_dator.png'),
                     full_page=True)
    finally:
        br.close()


def _steg3_pilar_iphone(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        _oppna_steg3(p, placement=(6.0, 4.5))
        p.screenshot(path=str(_OUT / 'steg3_pilar_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _steg3_invid_vagg_iphone(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        _oppna_steg3(p, placement=(6.0, 0.3))
        p.screenshot(path=str(_OUT / 'steg3_invid_vagg_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _steg3_zoom_klick_iphone(pw):
    br, p = _oppna(pw, _IPHONE)
    try:
        _oppna_steg3(p, placement=(6.0, 4.5))
        p.evaluate('''() => {
            var cv = document.getElementById('eld-canvas');
            var r = cv.getBoundingClientRect();
            var cx = eldOffX + 6.0 * eldScale;
            var cy = eldOffY + (eldBH - 4.5) * eldScale;
            var sx = r.width / cv.width, sy = r.height / cv.height;
            cv.dispatchEvent(new MouseEvent('click', {bubbles: true,
              clientX: r.left + cx * sx, clientY: r.top + cy * sy}));
            if (!eldZoom && _eldMobil() && eldPlacement) {
                _eldZoomVid(eldPlacement.x, eldPlacement.y);
                eldDrawCanvas();
            }
        }''')
        p.wait_for_timeout(300)
        p.screenshot(path=str(_OUT / 'steg3_zoom_klick_iphone.png'),
                     full_page=True)
    finally:
        br.close()


def _planritning_pdf(pw):
    import tempfile
    from shapely.geometry import Polygon
    from startklart.generators.planritning_inomhus import (
        generate_planritning_inomhus_pdf)
    poly = Polygon([(0.0, 0.0), (12.0, 0.0), (12.0, 9.0), (0.0, 9.0)])
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as f:
        pdf_path = f.name
    out, _, _ = generate_planritning_inomhus_pdf(
        poly, object_pos_m=(6.0, 4.5), trakt='LAHALL', block='12', enhet='9',
        output_path=pdf_path, rumsnamn='Kok',
        vaggsvar={'ytterv_material': '', 'riktning_grad': 270.0,
                  'bak': {}, 'vanster': {}, 'hoger': {}})
    import pymupdf
    doc = pymupdf.open(out)
    page = doc[0]
    pix = page.get_pixmap(dpi=140)
    pix.save(str(_OUT / 'planritning_pdf_sida1.png'))


def main():
    with sync_playwright() as pw:
        _steg1_kort_iphone(pw)
        _steg3_pilar_dator(pw)
        _steg3_pilar_iphone(pw)
        _steg3_invid_vagg_iphone(pw)
        _steg3_zoom_klick_iphone(pw)
        _planritning_pdf(pw)
    print('BILDER OK')


if __name__ == '__main__':
    sys.exit(main() or 0)
