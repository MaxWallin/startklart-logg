# -*- coding: utf-8 -*-
'''Session 277 TV extra: 0160 LAHALL 12:9 (tva byggnader).

Klick pa valrutan -> zip ska innehalla situationsplanen.'''
import json
import os
import time
import zipfile
from playwright.sync_api import sync_playwright

BAS = os.environ.get('BAS', 'http://localhost:8000')
UT = os.path.dirname(os.path.abspath(__file__))


def kor():
    log = {'anrop': [], 'zip': None, 'selectedBldg_fore_gen': None,
           'byggnader_on_prop': None}
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        page = ctx.new_page()
        page.on('response', lambda r: _logg(log, r))
        page.goto(BAS, wait_until='domcontentloaded', timeout=60000)
        page.evaluate('startRivning()')
        page.wait_for_selector('#wp1', state='visible', timeout=15000)
        page.evaluate('''(()=>{
            var k = KOMMUNER.find(x=>x.kod==="0160");
            var s = document.getElementById('rv-kommun');
            s.value = k.namn; s.dispatchEvent(new Event('change'));
        })()''')
        page.fill('#rv-trakt', 'LAH\u00c4LL')
        page.fill('#rv-block', '12')
        page.fill('#rv-enhet', '9')
        page.click('#btn-sok')
        page.wait_for_selector('#wp2.active', state='visible', timeout=90000)
        page.wait_for_timeout(3000)
        log['byggnader_on_prop'] = page.evaluate(
            '(rvData.byggnader||[]).filter(function(b){return b.on_property}).'
            'map(function(b){return {andamal:b.andamal, area:b.area_kvm, center:b.center}})')
        page.evaluate(r'''(()=>{
            var kort = document.querySelectorAll('#rv-byggval .byggval-card');
            for (var i=0;i<kort.length;i++) {
                var t = (kort[i].innerText||'').toLowerCase();
                if (t.indexOf('friligg')>=0 || t.indexOf('bostad')>=0) {
                    kort[i].click(); return;
                }
            }
            if (kort.length>0) kort[0].click();
        })()''')
        page.wait_for_timeout(800)
        log['selectedBldg_fore_gen'] = page.evaluate(
            'selectedBldg ? {lat: selectedBldg.lat, lon: selectedBldg.lon, '
            'andamal: selectedBldg.andamal, idx: selectedBldg._idx} : null')
        page.click('#btn-map-next')
        page.wait_for_selector('#wp3.active', state='visible', timeout=15000)
        page.evaluate('wizStep(4)')
        page.wait_for_timeout(400)
        page.evaluate('''(()=>{
            document.querySelectorAll('.seg-btn[data-value="Nej"]').forEach(
                function(b){ b.click(); });
        })()''')
        page.evaluate('rvMaterialNext && rvMaterialNext()')
        page.wait_for_timeout(400)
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
            page.wait_for_selector('#rv-zip-link:not(.hidden)', timeout=120000)
        except Exception as e:
            log['zip_err'] = str(e)
        page.wait_for_timeout(1500)
        zip_href = page.evaluate(
            "(()=>{var a=document.getElementById('rv-zip-link');"
            "return a?a.getAttribute('href'):null;})()")
        if zip_href:
            import urllib.request
            url = zip_href if zip_href.startswith('http') else (
                BAS + zip_href if zip_href.startswith('/') else BAS + '/' + zip_href)
            zpath = os.path.join(UT, 'zip_0160.zip')
            with urllib.request.urlopen(url, timeout=60) as r:
                data = r.read()
            with open(zpath, 'wb') as f:
                f.write(data)
            with zipfile.ZipFile(zpath) as z:
                log['zip'] = {'path': zpath, 'members': z.namelist(),
                              'bytes': len(data)}
                for n in z.namelist():
                    if 'ituation' in n:
                        z.extract(n, UT)
                        os.rename(os.path.join(UT, n),
                                  os.path.join(UT, 'situationsplan_0160.pdf'))
        br.close()
    return log


def _logg(log, resp):
    if 'situationsplan_rivning' in resp.url \
            or 'generate/rivning_zip' in resp.url:
        try:
            body = resp.text()
        except Exception:
            body = ''
        log['anrop'].append({'url': resp.url.split('?')[0],
                             'status': resp.status, 'body_head': body[:400]})


if __name__ == '__main__':
    ut = kor()
    print(json.dumps(ut, indent=2, ensure_ascii=False))
    with open(os.path.join(UT, 'kor_0160.json'), 'w', encoding='utf-8') as f:
        json.dump(ut, f, indent=2, ensure_ascii=False)
