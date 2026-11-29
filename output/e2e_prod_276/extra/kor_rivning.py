import os
import sys
import time
from playwright.sync_api import sync_playwright
BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))
vp_namn = sys.argv[1]
viewports = {'dator': {'width': 1280, 'height': 900}, 'iphone': {'width': 390, 'height': 844}}
vp = viewports[vp_namn]
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, channel='chrome', args=['--no-proxy-server'])
    ctx = b.new_context(viewport=vp)
    p = ctx.new_page()
    p.goto(BAS, wait_until='domcontentloaded', timeout=60000)
    time.sleep(2)
    p.evaluate('startRivning()')
    p.wait_for_selector('#wp1', state='visible', timeout=15000)
    p.evaluate('''(()=>{
        var k = KOMMUNER.find(x=>x.kod==="0162");
        var s = document.getElementById('rv-kommun');
        if (s) { s.value = k.namn; s.dispatchEvent(new Event('change')); }
    })()''')
    time.sleep(3)
    p.fill('#rv-trakt', 'MENJA')
    p.fill('#rv-block', '')
    p.fill('#rv-enhet', '6')
    p.click('#btn-sok')
    p.wait_for_selector('#wp2.active', state='visible', timeout=90000)
    time.sleep(5)
    p.screenshot(path=os.path.join(UT, 'rivning_byggnadsval_%s.png' % vp_namn), full_page=True)
    byggval_html = p.evaluate(r'''(()=>{
        var h = document.getElementById('rv-byggval');
        return h ? h.outerHTML.substring(0, 4000) : 'ingen';
    })()''')
    with open(os.path.join(UT, 'rivning_byggval_%s.html' % vp_namn), 'w') as f:
        f.write(byggval_html)
    byggval_syns = p.evaluate("(()=>{var e=document.getElementById('rv-byggval'); return !!(e && e.offsetParent!==null);})()")
    print('rv-byggval syns:', byggval_syns)
    byggval_items = p.evaluate(r'''(()=>{
        var items = document.querySelectorAll('#rv-byggval .byggval-item, #rv-byggval .ruta, #rv-byggval button, #rv-byggval .byggval-grid > *');
        var out = [];
        for (var i=0; i<items.length; i++) {
            var t = (items[i].innerText || '').trim();
            out.push({tag: items[i].tagName, cls: items[i].className, text: t.substring(0, 200)});
        }
        return out;
    })()''')
    print('byggval items:', byggval_items)
    text = p.evaluate(r'''(()=>{
        var sbc = document.getElementById('sbc-sub');
        return sbc ? (sbc.innerText || '').trim() : '';
    })()''')
    print('Vald byggnad #sbc-sub:', repr(text))
    karta = p.evaluate(r'''(()=>{
        var m = document.getElementById('rv-map');
        if (!m) return null;
        var r = m.getBoundingClientRect();
        return {w: r.width, h: r.height, syns: m.offsetParent !== null};
    })()''')
    print('karta rv-map:', karta)
    tiles = p.evaluate("document.querySelectorAll('#rv-map .leaflet-tile-container img').length")
    print('leaflet-tiles:', tiles)
    overlay = p.evaluate("document.querySelectorAll('#rv-map .leaflet-overlay-pane path').length")
    print('leaflet-overlay-paths:', overlay)
    ctx.close()
    b.close()
