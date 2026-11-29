# -*- coding: utf-8 -*-
'''Session 277 TW extra: ta screenshot av steg 3 (placering) for 0115
for att se om canvas ar hogre upp eller om polygon ar tom.'''
import os
import time
from playwright.sync_api import sync_playwright
BAS = 'http://127.0.0.1:8000'
UT = os.path.dirname(os.path.abspath(__file__))

with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True, channel='chrome')
    ctx = br.new_context(viewport={'width': 1600, 'height': 1200})
    page = ctx.new_page()
    page.goto(BAS, wait_until='domcontentloaded', timeout=60000)
    time.sleep(2)
    page.evaluate('startEldstad()')
    page.wait_for_selector('#eldp1', state='visible', timeout=15000)
    page.evaluate('''(()=>{
        var k = KOMMUNER.find(x=>x.kod==="0115");
        var s = document.getElementById('eld-kommun');
        s.value = k.namn; s.dispatchEvent(new Event('change'));
    })()''')
    time.sleep(1)
    page.fill('#eld-trakt', 'HACKSTA')
    page.fill('#eld-block', '1')
    page.fill('#eld-enhet', '14')
    page.click('#eld-btn-sok')
    page.wait_for_selector('#eldp2.active', state='visible', timeout=60000)
    time.sleep(3)
    page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')
    page.click('.marke-knapp[data-varumarke="Contura"]')
    time.sleep(0.5)
    page.evaluate(r'''(()=>{
        var k = document.querySelectorAll('.modell-knapp');
        for (var i=0;i<k.length;i++) {
            if ((k[i].innerText||'').indexOf('i8')>=0) { k[i].click(); return; }
        }
    })()''')
    time.sleep(1)
    page.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(0.3)
    page.evaluate('''(()=>{
        var btns = document.querySelectorAll('#eld-rokror-seg .seg-btn');
        for (var i=0;i<btns.length;i++) {
            if (btns[i].dataset.value==='150') { btns[i].click(); return; }
        }
    })()''')
    time.sleep(0.3)
    page.fill('#eld-montor-firma', 'TestfirmanAB')
    page.select_option('#eld-barande-konstruktion', 'betongplatta')
    page.select_option('#eld-forbranningsluft', 'rumsluft')
    time.sleep(0.3)
    page.evaluate('eldGoToPlacering()')
    time.sleep(3)
    canvas = page.evaluate(
        '(()=>{var c=document.getElementById("eld-canvas");'
        'var r=c.getBoundingClientRect();'
        'return {x:r.left,y:r.top,w:r.width,h:r.height,'
        'poly:(eldLocalCoords||[]).length};})()')
    print('canvas:', canvas)
    page.screenshot(path=os.path.join(UT, 'steg3_0115.png'),
                    full_page=True)
    br.close()
