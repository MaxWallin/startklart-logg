# -*- coding: utf-8 -*-
'''Session 277 TV: reproducera rivningens situationsplan-flode pa tre satt.

(a) klick pa valrutan
(b) klick pa byggnaden i kartan
(c) forst kartan sedan rutan
'''
import json
import os
import sys
import time
import zipfile
from playwright.sync_api import sync_playwright

BAS = os.environ.get('BAS', 'http://localhost:8000')
UT = os.path.dirname(os.path.abspath(__file__))


def _kor_satt(satt, viewport):
    log = {'satt': satt, 'viewport': viewport, 'anrop': [], 'zip': None,
           'selectedBldg_fore_gen': None, 'rv_plan_checked': None}
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport=viewport)
        page = ctx.new_page()

        def on_response(resp):
            if 'situationsplan_rivning' in resp.url \
                    or 'generate/rivning_zip' in resp.url \
                    or 'generate/kontrollplan_rivning' in resp.url \
                    or 'generate/rivningsplan' in resp.url:
                try:
                    body = resp.text()
                except Exception:
                    body = ''
                log['anrop'].append({'url': resp.url.split('?')[0],
                                     'status': resp.status,
                                     'body_head': body[:400]})

        page.on('response', on_response)
        page.goto(BAS, wait_until='domcontentloaded', timeout=60000)
        page.evaluate('startRivning()')
        page.wait_for_selector('#wp1', state='visible', timeout=15000)
        page.evaluate('''(()=>{
            var k = KOMMUNER.find(x=>x.kod==="0162");
            var s = document.getElementById('rv-kommun');
            s.value = k.namn; s.dispatchEvent(new Event('change'));
        })()''')
        page.fill('#rv-trakt', 'MENJA')
        page.fill('#rv-enhet', '6')
        page.click('#btn-sok')
        page.wait_for_selector('#wp2.active', state='visible', timeout=90000)
        page.wait_for_timeout(2500)

        if satt == 'a':
            page.evaluate(r'''(()=>{
                var kort = document.querySelectorAll('#rv-byggval .byggval-card');
                for (var i=0;i<kort.length;i++) {
                    if ((kort[i].innerText||'').indexOf('Friliggande') !== -1) {
                        kort[i].click(); return;
                    }
                }
            })()''')
        elif satt == 'b':
            page.wait_for_timeout(3000)
            page.evaluate('''(()=>{
                var vald = null;
                for (var i=0;i<rvData.byggnader.length;i++) {
                    var b = rvData.byggnader[i];
                    if (b.on_property && (b.andamal||'').toLowerCase().replace(/\u00e5/g,'a').indexOf('smahus friliggande')>=0) {
                        vald = i; break;
                    }
                }
                if (vald === null) return;
                var poly = rvLayers.bldgs[vald];
                selectBuilding(rvData.byggnader[vald], vald, poly || null);
            })()''')
        else:
            page.wait_for_timeout(3000)
            page.evaluate('''(()=>{
                var vald = null;
                for (var i=0;i<rvData.byggnader.length;i++) {
                    var b = rvData.byggnader[i];
                    if (b.on_property && (b.andamal||'').toLowerCase().replace(/\u00e5/g,'a').indexOf('smahus friliggande')>=0) {
                        vald = i; break;
                    }
                }
                if (vald !== null && rvLayers.bldgs[vald] && typeof rvLayers.bldgs[vald].fire === 'function') {
                    rvLayers.bldgs[vald].fire('click');
                } else if (vald !== null) {
                    selectBuilding(rvData.byggnader[vald], vald, rvLayers.bldgs[vald] || null);
                }
            })()''')
            page.wait_for_timeout(500)
            page.evaluate(r'''(()=>{
                var kort = document.querySelectorAll('#rv-byggval .byggval-card');
                for (var i=0;i<kort.length;i++) {
                    if ((kort[i].innerText||'').indexOf('Friliggande') !== -1) {
                        kort[i].click(); return;
                    }
                }
            })()''')

        page.wait_for_timeout(600)
        log['selectedBldg_fore_gen'] = page.evaluate(
            'selectedBldg ? {lat: selectedBldg.lat, lon: selectedBldg.lon, '
            'andamal: selectedBldg.andamal, idx: selectedBldg._idx} : null')
        page.click('#btn-map-next')
        page.wait_for_selector('#wp3.active', state='visible', timeout=15000)
        log['rv_plan_checked'] = page.evaluate(
            "document.getElementById('rv-plan').checked")
        page.evaluate('wizStep(4)')
        page.wait_for_timeout(500)
        page.evaluate('''(()=>{
            var all = document.querySelectorAll('.seg-btn[data-value="Nej"]');
            all.forEach(function(b){ b.click(); });
        })()''')
        page.evaluate("rvMaterialNext && rvMaterialNext()")
        page.wait_for_timeout(500)
        page.evaluate(r'''(()=>{
            var btns = document.querySelectorAll('button');
            for (var i=0;i<btns.length;i++) {
                if ((btns[i].innerText||'').indexOf('Generera')>=0
                    && btns[i].offsetParent !== null) {
                    btns[i].click(); return;
                }
            }
        })()''')
        try:
            page.wait_for_selector('#rv-zip-link:not(.hidden)', timeout=90000)
        except Exception as e:
            log['zip_err'] = str(e)
        page.wait_for_timeout(1500)
        zip_href = page.evaluate(
            "(()=>{var a=document.getElementById('rv-zip-link');"
            "return a?a.getAttribute('href'):null;})()")
        if zip_href:
            import urllib.request
            if zip_href.startswith('http'):
                url = zip_href
            elif zip_href.startswith('/'):
                url = BAS + zip_href
            else:
                url = BAS + '/' + zip_href
            zpath = os.path.join(UT, 'zip_%s_%s.zip' % (satt, log['viewport']['width']))
            with urllib.request.urlopen(url, timeout=60) as r:
                data = r.read()
            with open(zpath, 'wb') as f:
                f.write(data)
            with zipfile.ZipFile(zpath) as z:
                log['zip'] = {'path': zpath, 'members': z.namelist(),
                              'bytes': len(data)}
        br.close()
    return log


if __name__ == '__main__':
    ut = {}
    for satt in ('a', 'b', 'c'):
        for v_namn, v in (('dator', {'width': 1280, 'height': 900}),
                           ('iphone', {'width': 390, 'height': 844})):
            k = satt + '_' + v_namn
            print('=== KORRER', k)
            try:
                ut[k] = _kor_satt(satt, v)
            except Exception as e:
                ut[k] = {'fel': str(e)}
            print(json.dumps(ut[k], indent=2, ensure_ascii=False))
    with open(os.path.join(UT, 'tre_satt.json'), 'w', encoding='utf-8') as f:
        json.dump(ut, f, indent=2, ensure_ascii=False)
    sys.exit(0)
