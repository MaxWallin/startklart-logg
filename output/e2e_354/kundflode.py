# -*- coding: utf-8 -*-
'''Session 354 - kundflode lokalt mot localhost:8000 (KUNDFLODE=1).

Driver samma klickvag som scripts/e2e_prod.py men mockar Leaflet och
blockerar unpkg.com (ingen natverksatkomst dar). Kor 0160 och 0188 fram
till Handlingar.'''
import json
import os
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'scripts'))
import e2e_prod as EP


_URL = 'http://localhost:8000'
_OUT = pathlib.Path(__file__).resolve().parent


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


def _skapa_args(kommun, trakt, block, enhet, ut):
    class _A:
        pass
    a = _A()
    a.bas = _URL
    a.kommun = kommun
    a.trakt = trakt
    a.block = block
    a.enhet = enhet
    a.ut = ut
    a.rokkanal = 'befintlig'
    a.takform = 'sadeltak'
    a.vagghojd = '2,7'
    a.taklutning = '27'
    a.skorsten_over_nock = '1,0'
    a.konstruktion = 'betongplatta'
    a.forbranningsluft = 'rumsluft'
    a.skicka = False
    return a


def _kor_fall(pw, kommun, trakt, block, enhet, bild_namn):
    out = str(_OUT / ('kundflode_' + kommun))
    svar_json = os.path.join(out, 'svar.json')
    if os.path.exists(svar_json):
        os.remove(svar_json)
    os.makedirs(out, exist_ok=True)
    args = _skapa_args(kommun, trakt, block, enhet, out)
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': 1600, 'height': 1200})
    page = ctx.new_page()
    try:
        page.add_init_script(_MOCK_L)
        page.route('**/unpkg.com/**', lambda r: r.abort())
        page.goto(_URL, timeout=30000)
        page.wait_for_timeout(500)
        page.set_viewport_size({'width': 1600, 'height': 1200})
        fasad_args = {
            'takform': args.takform, 'vagghojd': args.vagghojd,
            'taklutning': args.taklutning,
            'skorsten_over_nock': args.skorsten_over_nock,
        }
        run_id, zip_href = EP._fyll_eldstad(
            page, args.trakt, args.block, args.enhet, args.kommun,
            rokkanal=args.rokkanal, fasad=fasad_args,
            konstruktion=args.konstruktion,
            forbranningsluft=args.forbranningsluft)
        doc_rows = page.evaluate(
            '() => document.querySelectorAll(".doc-item").length')
        print('%s: run_id=%s doc_items=%s' % (kommun, run_id, doc_rows))
        page.screenshot(path=str(_OUT / bild_namn), full_page=True)
        return doc_rows
    finally:
        br.close()


def main():
    with sync_playwright() as pw:
        n1 = _kor_fall(pw, '0160', 'LAH\u00c4LL', '12', '9',
                       'handlingar_0160.png')
        n2 = _kor_fall(pw, '0188', 'MARUM', '8', '32',
                       'handlingar_0188.png')
    if n1 < 1 or n2 < 1:
        print('STOPP: tomt doc-item: 0160=%s 0188=%s' % (n1, n2))
        return 1
    print('KUNDFLODE OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
