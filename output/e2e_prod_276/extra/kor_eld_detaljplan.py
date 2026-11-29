import os
import time
from playwright.sync_api import sync_playwright
BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, channel='chrome', args=['--no-proxy-server'])
    ctx = b.new_context(viewport={'width': 1280, 'height': 900})
    p = ctx.new_page()
    p.goto(BAS, wait_until='domcontentloaded', timeout=60000)
    time.sleep(2)
    p.evaluate('startEldstad()')
    p.wait_for_selector('#eldp1', state='visible', timeout=15000)
    p.evaluate('''(()=>{
        var k = KOMMUNER.find(x=>x.kod==="0160");
        var s = document.getElementById('eld-kommun');
        s.value = k.namn; s.dispatchEvent(new Event('change'));
    })()''')
    time.sleep(3)
    p.fill('#eld-trakt', 'LAHÄLL')
    p.fill('#eld-block', '12')
    p.fill('#eld-enhet', '9')
    p.click('#eld-btn-sok')
    p.wait_for_selector('#eldp2', state='visible', timeout=60000)
    time.sleep(3)
    p.click('#eld-brand-grid .brand-card')
    time.sleep(0.8)
    p.evaluate('''(()=>{
        var sel = document.getElementById('eld-mod-sel');
        for (var i=0; i<sel.options.length; i++) {
            if (sel.options[i].text.trim() === 'i8' && sel.options[i].value !== '') {
                sel.value = sel.options[i].value;
                sel.dispatchEvent(new Event('change'));
                return;
            }
        }
    })()''')
    time.sleep(1.5)
    rokror_syns = p.evaluate("(()=>{var e=document.getElementById('eld-rokror-wrap'); return !!(e && e.offsetParent!==null);})()")
    print('rokror-wrap efter Contura i8:', rokror_syns)
    p.click('[name="rokkanal"][value="utanpaliggande"]')
    time.sleep(1.5)
    detaljplan_utan = p.evaluate(r'''(()=>{
        var alla = document.querySelectorAll('#eldp2 *');
        for (var i=0; i<alla.length; i++) {
            var t = (alla[i].innerText || '').trim();
            if (t.toLowerCase().indexOf('detaljplan') !== -1 && alla[i].offsetParent !== null) {
                return (alla[i].id||'')+'/'+(alla[i].className||'').substring(0,80)+'|'+t.substring(0,200);
            }
        }
        return 'ingen';
    })()''')
    print('detaljplan vid utanpaliggande:', detaljplan_utan)
    p.screenshot(path=os.path.join(UT, 'eld_detaljplan.png'), full_page=True)
    p.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(1.5)
    detaljplan_bef = p.evaluate(r'''(()=>{
        var alla = document.querySelectorAll('#eldp2 *');
        for (var i=0; i<alla.length; i++) {
            var t = (alla[i].innerText || '').trim();
            if (t.toLowerCase().indexOf('detaljplan') !== -1 && alla[i].offsetParent !== null) {
                return (alla[i].id||'')+'/'+(alla[i].className||'').substring(0,80)+'|'+t.substring(0,200);
            }
        }
        return 'ingen';
    })()''')
    print('detaljplan vid befintlig:', detaljplan_bef)
    entreprenor = p.evaluate(r'''(()=>{
        var sections = document.querySelectorAll('#eldp2 .section');
        for (var i=0; i<sections.length; i++) {
            var lbl = sections[i].querySelector('.section-label');
            if (lbl && (lbl.innerText || '').toUpperCase().indexOf('ENTREPREN') !== -1) {
                var fields = sections[i].querySelectorAll('.field');
                var out = [];
                for (var j=0; j<fields.length; j++) {
                    if (fields[j].offsetParent !== null) {
                        var lab = fields[j].querySelector('label');
                        out.push(lab ? lab.innerText.trim() : '');
                    }
                }
                return out;
            }
        }
        return [];
    })()''')
    print('entreprenor labels:', entreprenor)
    p.screenshot(path=os.path.join(UT, 'eld_steg2.png'), full_page=True)
    ctx.close()
    b.close()
