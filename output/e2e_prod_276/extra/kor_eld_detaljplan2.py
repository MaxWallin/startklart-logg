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

    for v in ['befintlig', 'invandig', 'utanpaliggande']:
        p.click('[name="rokkanal"][value="%s"]' % v)
        time.sleep(1.2)
        info = p.evaluate(r'''(()=>{
            var utanpa = document.getElementById('eld-utanpa-falt');
            var planCheck = document.getElementById('eld-plan');
            return {
                utanpa_syns: !!(utanpa && utanpa.offsetParent !== null),
                utanpa_display: utanpa ? utanpa.style.display : 'ingen',
                plan_syns: !!(planCheck && planCheck.offsetParent !== null)
            };
        })()''')
        print('rokkanal=%s info=%s' % (v, info))

    # Snapshot ENTREPRENÖR-sektionen
    ent_html = p.evaluate(r'''(()=>{
        var sections = document.querySelectorAll('#eldp2 .wiz-card, #eldp2 .section');
        for (var i=0; i<sections.length; i++) {
            var lbl = sections[i].querySelector('.section-label, .wiz-card-title, h3, h4');
            if (lbl && (lbl.innerText || '').toUpperCase().indexOf('ENTREPREN') !== -1) {
                return sections[i].outerHTML.substring(0, 3000);
            }
        }
        return 'ingen';
    })()''')
    with open(os.path.join(UT, 'eld_entreprenor.html'), 'w') as f:
        f.write(ent_html)
    ent_syn_labels = p.evaluate(r'''(()=>{
        var out = [];
        var sections = document.querySelectorAll('#eldp2 .wiz-card, #eldp2 .section');
        for (var i=0; i<sections.length; i++) {
            var lbl = sections[i].querySelector('.section-label, .wiz-card-title, h3, h4');
            if (lbl && (lbl.innerText || '').toUpperCase().indexOf('ENTREPREN') !== -1) {
                var labs = sections[i].querySelectorAll('label');
                for (var j=0; j<labs.length; j++) {
                    if (labs[j].offsetParent !== null) {
                        var t = (labs[j].innerText || '').trim();
                        if (t) out.push(t);
                    }
                }
                return out;
            }
        }
        return out;
    })()''')
    print('entreprenor synliga labels:', ent_syn_labels)

    p.screenshot(path=os.path.join(UT, 'eld_detaljplan.png'), full_page=True)
    # Switch back to utanpaliggande for the detaljplan screenshot
    p.click('[name="rokkanal"][value="utanpaliggande"]')
    time.sleep(1.2)
    p.screenshot(path=os.path.join(UT, 'eld_detaljplan_utanpa.png'), full_page=True)
    ctx.close()
    b.close()
