'''Fullt rivningsflode for 0162 MENJA 6 - via Bedomning med inom-detaljplan.'''
import os
import time
import zipfile
from playwright.sync_api import sync_playwright
BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, channel='chrome', args=['--no-proxy-server'])
    ctx = b.new_context(viewport={'width': 1600, 'height': 1200})
    page = ctx.new_page()
    page.goto(BAS, wait_until='domcontentloaded', timeout=60000)
    time.sleep(2)
    page.evaluate('startRivning()')
    page.wait_for_selector('#wp1', state='visible', timeout=15000)
    page.evaluate('''(()=>{
        var k = KOMMUNER.find(x=>x.kod==="0162");
        var s = document.getElementById('rv-kommun');
        s.value = k.namn; s.dispatchEvent(new Event('change'));
    })()''')
    time.sleep(3)
    page.fill('#rv-trakt', 'MENJA')
    page.fill('#rv-enhet', '6')
    page.click('#btn-sok')
    page.wait_for_selector('#wp2.active', state='visible', timeout=90000)
    time.sleep(5)
    page.evaluate(r'''(()=>{
        var cards = document.querySelectorAll('#rv-byggval .byggval-card');
        for (var i=0; i<cards.length; i++) {
            if ((cards[i].innerText || '').indexOf('Friliggande') !== -1) {
                cards[i].click(); return;
            }
        }
    })()''')
    time.sleep(2)
    page.click('#btn-map-next')
    page.wait_for_selector('#wp3.active', state='visible', timeout=15000)
    time.sleep(2)
    # Check that detaljplan is on
    plan_val = page.evaluate("document.getElementById('rv-plan').checked")
    print('rv-plan checked:', plan_val)
    if not plan_val:
        page.check('#rv-plan')
    time.sleep(0.5)
    docs_after = page.evaluate(r'''(()=>{
        // Trigger renderBedomning
        if (typeof renderBedomning === 'function') renderBedomning();
        var fs = document.getElementById('rv-fasad-foto-sec');
        return {plan: document.getElementById('rv-plan').checked, fasadFoto: fs ? fs.style.display : 'ingen'};
    })()''')
    print('docs state:', docs_after)
    # Nasta to Material step
    page.click('#btn-rv-next')
    time.sleep(2)
    # Material: fill minimum
    try:
        page.evaluate('wizStep(4)')
    except Exception:
        pass
    time.sleep(1)
    # Bilder: skip (no foton needed if situationsplan not required OR if inga_foton visible)
    # Just move forward
    page.evaluate('''(()=>{
        // Click any Nasta button in Material step
        var btns = document.querySelectorAll('button');
        for (var i=0; i<btns.length; i++) {
            if ((btns[i].innerText || '').trim() === 'Nästa' && btns[i].offsetParent !== null) {
                btns[i].click(); return;
            }
        }
    })()''')
    time.sleep(2)
    page.evaluate('''(()=>{
        var btns = document.querySelectorAll('button');
        for (var i=0; i<btns.length; i++) {
            if ((btns[i].innerText || '').trim() === 'Nästa' && btns[i].offsetParent !== null) {
                btns[i].click(); return;
            }
        }
    })()''')
    time.sleep(2)
    # Try Generera
    page.evaluate(r'''(()=>{
        var btns = document.querySelectorAll('button');
        for (var i=0; i<btns.length; i++) {
            if ((btns[i].innerText || '').indexOf('Generera') !== -1 && btns[i].offsetParent !== null) {
                btns[i].click(); return;
            }
        }
    })()''')
    try:
        page.wait_for_selector('#rv-zip-link:not(.hidden)', timeout=240000)
    except Exception as e:
        print('zip-link vantan fel:', e)
        page.screenshot(path=os.path.join(UT, 'rivning_generera_fel.png'), full_page=True)
    time.sleep(2)
    zip_href = page.evaluate("(()=>{var a=document.getElementById('rv-zip-link'); return a?a.getAttribute('href'):null;})()")
    print('zip_href:', zip_href)
    if zip_href:
        import urllib.parse
        import requests
        url = urllib.parse.urljoin(BAS, zip_href)
        r = requests.get(url, timeout=60)
        zpath = os.path.join(UT, 'rivning_paket2.zip')
        with open(zpath, 'wb') as f:
            f.write(r.content)
        with zipfile.ZipFile(zpath) as z:
            names = z.namelist()
            print('rivning arcnames2:', names)
            for n in names:
                if 'ituation' in n.lower():
                    z.extract(n, UT)
                    print('extracted:', n)
    ctx.close()
    b.close()
