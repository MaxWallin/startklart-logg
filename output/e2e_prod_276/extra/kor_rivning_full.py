'''Fullt rivningsflode for 0162 MENJA 6 - laddar ner zip och situationsplan.
Playwright via webbgranssnittet. Inga API-anrop utover det e-tjansten gor sjalv.
'''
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

    # Valj Friliggande smahus
    page.evaluate(r'''(()=>{
        var cards = document.querySelectorAll('#rv-byggval .byggval-card');
        for (var i=0; i<cards.length; i++) {
            if ((cards[i].innerText || '').indexOf('Friliggande') !== -1) {
                cards[i].click(); return;
            }
        }
    })()''')
    time.sleep(2)
    sbc_text = page.evaluate("(()=>{var e=document.getElementById('sbc-sub'); return e ? (e.innerText||'').trim() : '';})()")
    print('Vald byggnad #sbc-sub efter klick:', repr(sbc_text))
    page.screenshot(path=os.path.join(UT, 'rivning_vald_byggnad.png'), full_page=True)

    # Nasta till Bedomning
    page.click('#btn-map-next')
    page.wait_for_selector('#wp3.active', state='visible', timeout=15000)
    time.sleep(2)
    # Material: next
    page.evaluate('wizStep(4)')
    page.wait_for_selector('#wpm.active, #wp4.active, #wp5.active', state='visible', timeout=15000)
    time.sleep(1)
    # Click through steps until handlingar
    # Material step
    try:
        page.click('#btn-material-next, button:has-text("Nasta")', timeout=5000)
    except Exception:
        pass
    time.sleep(1)
    # Bilder step - skip
    try:
        page.click('button:has-text("Nasta"), #btn-bilder-next', timeout=5000)
    except Exception:
        pass
    time.sleep(1)
    # Handlingar - click Generera
    gen_btns = page.evaluate(r'''(()=>{
        var btns = document.querySelectorAll('button');
        var out = [];
        for (var i=0; i<btns.length; i++) {
            if ((btns[i].innerText || '').indexOf('Generera') !== -1 && btns[i].offsetParent !== null) {
                out.push({id: btns[i].id, text: btns[i].innerText.substring(0,40)});
            }
        }
        return out;
    })()''')
    print('Generera-knappar:', gen_btns)
    # Try to click first Generera
    try:
        page.evaluate(r'''(()=>{
            var btns = document.querySelectorAll('button');
            for (var i=0; i<btns.length; i++) {
                if ((btns[i].innerText || '').indexOf('Generera') !== -1 && btns[i].offsetParent !== null) {
                    btns[i].click(); return;
                }
            }
        })()''')
    except Exception as e:
        print('generera klick fel:', e)
    # Wait for zip-link
    try:
        page.wait_for_selector('#rv-zip-link:not(.hidden)', timeout=240000)
    except Exception as e:
        print('vantade pa zip-link - fel:', e)
    time.sleep(2)
    zip_href = page.evaluate("(()=>{var a=document.getElementById('rv-zip-link'); return a?a.getAttribute('href'):null;})()")
    print('zip_href:', zip_href)
    page.screenshot(path=os.path.join(UT, 'rivning_handlingar.png'), full_page=True)
    # Download zip via requests (same session cookies not needed since public URL)
    if zip_href:
        import urllib.parse
        import requests
        url = urllib.parse.urljoin(BAS, zip_href)
        r = requests.get(url, timeout=60)
        zpath = os.path.join(UT, 'rivning_paket.zip')
        with open(zpath, 'wb') as f:
            f.write(r.content)
        print('zip_bytes:', len(r.content))
        with zipfile.ZipFile(zpath) as z:
            names = z.namelist()
            print('rivning arcnames:', names)
            png = [n for n in names if n.lower().endswith('.png')]
            print('rivning .png:', png)
            # Extract situationsplan
            for n in names:
                if 'ituation' in n:
                    z.extract(n, UT)
                    print('extracted:', n)
    ctx.close()
    b.close()
