# -*- coding: utf-8 -*-
'''Skarmbilder av 'Vald byggnad'-kortet (session 470), riktiga flodet.
Taby LAHALL 12:9, KUNDFLODE=1.'''
import os
import sys

from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
OUT = os.path.dirname(os.path.abspath(__file__))


def _kor(fil, viewport):
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport=viewport)
        p = ctx.new_page()
        p.goto(URL, wait_until='networkidle', timeout=60000)
        p.wait_for_function('window._KUNDFLODE === true', timeout=5000)
        p.evaluate(
            "document.getElementById('view-cats').classList.add('hidden');"
            "document.getElementById('view-actions').classList.remove('hidden');"
            "var ve=document.getElementById('view-eldstad');"
            "if (ve) { ve.classList.remove('hidden'); ve.style.display=''; }"
            "startEldstad();"
            "document.getElementById('eld-kommun').value = 'T\u00e4by';"
            "document.getElementById('eld-trakt').value = 'LAH\u00c4LL';"
            "document.getElementById('eld-block').value = '12';"
            "document.getElementById('eld-enhet').value = '9';"
            "eldSearch();"
        )
        p.wait_for_function(
            "() => !document.getElementById('eld-steg1-efter-sok').classList.contains('hidden')",
            timeout=30000)
        p.wait_for_timeout(1500)
        p.evaluate(r'''() => {
          var bs = (eldData && eldData.byggnader) || [];
          var idx = -1, maxA = -1;
          for (var i = 0; i < bs.length; i++) {
            if (bs[i].on_property && (bs[i].area_kvm || 0) > maxA) {
              maxA = bs[i].area_kvm || 0; idx = i;
            }
          }
          if (idx >= 0) {
            var poly = (eldMapLayers && eldMapLayers.bldgs && eldMapLayers.bldgs[idx]) || null;
            _eldSelectBuilding(bs[idx], idx, poly);
          }
        }''')
        p.wait_for_function(
            "() => document.getElementById('eld-sel-fastighetstyp')"
            " && document.getElementById('eld-sel-fastighetstyp').style.display !== 'none'",
            timeout=10000)
        p.wait_for_timeout(500)
        kort = p.locator('#eld-sel-bldg-card')
        kort.screenshot(path=os.path.join(OUT, fil))
        txt = p.evaluate(r'''() => {
          var ids = ['eld-sel-sub','eld-sel-fastighetstyp',
                     'eld-sel-narmaste-bostad','eld-sel-lm-kalla'];
          var r = {};
          ids.forEach(function(id){
            var e = document.getElementById(id);
            r[id] = e ? {display: e.style.display||'(default)',
                         text: e.textContent} : null;
          });
          return r;
        }''')
        print(fil, '->', txt)
        br.close()


if __name__ == '__main__':
    _kor('steg1_vald_byggnad_dator.png', {'width': 1440, 'height': 900})
    _kor('steg1_vald_byggnad_iphone.png', {'width': 390, 'height': 844})
    print('OK')
