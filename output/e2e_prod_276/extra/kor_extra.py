'''Extra kontroller for session 276. Chrome via Playwright mot https://startklart.ai.
Ingen kod andras. TLS pa.'''
import os
import sys
import time
import zipfile

from playwright.sync_api import sync_playwright

BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))

LOG = []


def logga(rad):
    LOG.append(rad)
    print(rad, flush=True)


def _nytt_ctx(pw, viewport):
    b = pw.chromium.launch(headless=True, channel='chrome', args=['--no-proxy-server'])
    ctx = b.new_context(viewport=viewport)
    return b, ctx


def kontroll_startsida(pw):
    logga('--- 4. Startsidan: flamma Eldstad, Installationer orord ---')
    for namn, vp in [('startsida_dator.png', {'width': 1280, 'height': 900}),
                      ('startsida_iphone.png', {'width': 390, 'height': 844})]:
        b, ctx = _nytt_ctx(pw, vp)
        p = ctx.new_page()
        p.goto(BAS, wait_until='domcontentloaded', timeout=30000)
        time.sleep(1.5)
        p.screenshot(path=os.path.join(UT, namn), full_page=True)
        html = p.evaluate('document.getElementById("cat-grid") ? document.getElementById("cat-grid").outerHTML : ""')
        with open(os.path.join(UT, 'startsida_cat_grid_%s.html' % namn.replace('.png','')), 'w') as f:
            f.write(html or '')
        ctx.close()
        b.close()
    logga('skrev startsida_dator.png, startsida_iphone.png + cat_grid HTML')


def kontroll_montor_404(pw):
    logga('--- 5. Montorsflode stangt: GET / + POST /api/mejl/forhandsvisa ---')
    b, ctx = _nytt_ctx(pw, {'width': 1280, 'height': 900})
    p = ctx.new_page()
    r = p.goto(BAS, wait_until='domcontentloaded', timeout=30000)
    logga('GET / status=%s' % r.status)
    html = p.content()
    logga('byte_count=%s' % len(html))
    pilot = p.evaluate("(()=>{var e=document.getElementById('pilot-info'); return e?e.innerText:'';})()")
    logga('pilot_info text:\n' + (pilot or ''))
    body = {
        'run_id': 'eldstad_test_noexists',
        'kommun_kod': '0160',
        'kund_namn': 'Anna Andersson',
        'kund_epost': 'info@startklart.ai',
        'montor_firma': 'Testfirma AB'
    }
    import json
    import urllib.request
    req = urllib.request.Request(
        BAS + '/api/mejl/forhandsvisa',
        data=json.dumps(body).encode(),
        headers={'Content-Type': 'application/json'},
        method='POST')
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            logga('POST /api/mejl/forhandsvisa status=%s body=%s' % (resp.status, resp.read().decode()))
    except urllib.error.HTTPError as e:
        logga('POST /api/mejl/forhandsvisa status=%s body=%s' % (e.code, e.read().decode()))
    ctx.close()
    b.close()


def kontroll_eldstad_0160_steg2(pw):
    logga('--- 1. Eldstad 0160: steg 2 empty + marke + rokror dolt + detaljplan + inget tilluft ---')
    for namn, vp in [('eld_tomma.png', {'width': 1280, 'height': 900}),
                      ('eld_tomma_iphone.png', {'width': 390, 'height': 844})]:
        b, ctx = _nytt_ctx(pw, vp)
        p = ctx.new_page()
        p.goto(BAS, wait_until='domcontentloaded', timeout=30000)
        time.sleep(1.5)
        p.evaluate('startEldstad()')
        p.wait_for_selector('#eldp1', state='visible', timeout=10000)
        p.evaluate('''(()=>{
            var k = KOMMUNER.find(x=>x.kod==="0160");
            var s = document.getElementById('eld-kommun');
            s.value = k.namn;
            s.dispatchEvent(new Event('change'));
        })()''')
        time.sleep(2)
        p.fill('#eld-trakt', 'LAHÄLL')
        p.fill('#eld-block', '12')
        p.fill('#eld-enhet', '9')
        p.click('#eld-btn-sok')
        p.wait_for_selector('#eldp2', state='visible', timeout=60000)
        time.sleep(2)
        p.screenshot(path=os.path.join(UT, namn), full_page=True)
        if namn == 'eld_tomma.png':
            klick_fel = ''
            try:
                p.evaluate('eldGoToPlacering()')
            except Exception as e:
                klick_fel = str(e)
            time.sleep(0.5)
            p3_syns = p.evaluate("(()=>{var e=document.getElementById('eldp3'); return !!(e && e.classList.contains('active'));})()")
            logga('efter eldGoToPlacering utan ifylla fält: p3_active=%s klick_fel=%s' % (p3_syns, klick_fel))
            invalid_fields = p.evaluate(r'''(()=>{
                var all = document.querySelectorAll('#eldp2 .invalid, #eldp2 [aria-invalid="true"], #eldp2 .field--error');
                var out = [];
                for (var i=0; i<all.length; i++) { out.push(all[i].id || all[i].className); }
                return out;
            })()''')
            logga('invalid-markerade element i #eldp2: ' + repr(invalid_fields))
            marke_syns = p.evaluate("(()=>{var e=document.querySelector('#eld-brand-grid .brand-card'); return !!(e && e.offsetParent!==null);})()")
            logga('varumarke-knapp syns: ' + str(marke_syns))
            rokror_syns = p.evaluate("(()=>{var e=document.getElementById('eld-rokror-wrap'); return !!(e && e.offsetParent!==null);})()")
            logga('rokror-wrap syns innan modellval: ' + str(rokror_syns))
            tilluft_syns = p.evaluate("(()=>{var e=document.getElementById('eld-tilluft-sec') || document.getElementById('eld-tilluftsintag-grannhus'); return !!(e);})()")
            logga('tilluft-element finns i DOM: ' + str(tilluft_syns))
            p.screenshot(path=os.path.join(UT, 'eld_tomma_efter_klick.png'), full_page=True)
        ctx.close()
        b.close()

    b, ctx = _nytt_ctx(pw, {'width': 1280, 'height': 900})
    p = ctx.new_page()
    p.goto(BAS, wait_until='domcontentloaded', timeout=30000)
    time.sleep(1.5)
    p.evaluate('startEldstad()')
    p.wait_for_selector('#eldp1', state='visible', timeout=10000)
    p.evaluate('''(()=>{
        var k = KOMMUNER.find(x=>x.kod==="0160");
        var s = document.getElementById('eld-kommun');
        s.value = k.namn; s.dispatchEvent(new Event('change'));
    })()''')
    time.sleep(2)
    p.fill('#eld-trakt', 'LAHÄLL')
    p.fill('#eld-block', '12')
    p.fill('#eld-enhet', '9')
    p.click('#eld-btn-sok')
    p.wait_for_selector('#eldp2', state='visible', timeout=60000)
    time.sleep(2)
    p.click('#eld-brand-grid .brand-card')
    time.sleep(0.5)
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
    time.sleep(1)
    rokror_syns = p.evaluate("(()=>{var e=document.getElementById('eld-rokror-wrap'); return !!(e && e.offsetParent!==null);})()")
    logga('rokror-wrap syns efter Contura i8 (registermodell): ' + str(rokror_syns))
    p.click('[name="rokkanal"][value="utanpaliggande"]')
    time.sleep(1)
    detaljplan_syns = p.evaluate(r'''(()=>{
        var el = document.querySelector('[data-section="detaljplan"], #eld-detaljplan-wrap, #eld-detaljplan');
        if (!el) {
            var alla = document.querySelectorAll('#eldp2 *');
            for (var i=0; i<alla.length; i++) {
                var t = (alla[i].innerText || '').toLowerCase();
                if (t.indexOf('detaljplan') !== -1 && alla[i].offsetParent !== null) {
                    return alla[i].tagName + ':' + (alla[i].id || alla[i].className || '').substring(0,80);
                }
            }
            return 'ingen';
        }
        return el.offsetParent !== null ? 'synlig' : 'dold';
    })()''')
    logga('detaljplanrutan vid utanpaliggande: ' + repr(detaljplan_syns))
    p.screenshot(path=os.path.join(UT, 'eld_detaljplan.png'), full_page=True)
    p.click('[name="rokkanal"][value="befintlig"]')
    time.sleep(1)
    detaljplan_syns2 = p.evaluate(r'''(()=>{
        var alla = document.querySelectorAll('#eldp2 *');
        for (var i=0; i<alla.length; i++) {
            var t = (alla[i].innerText || '').toLowerCase();
            if (t.indexOf('detaljplan') !== -1 && alla[i].offsetParent !== null) {
                return alla[i].tagName + ':' + (alla[i].id || alla[i].className || '').substring(0,80);
            }
        }
        return 'ingen';
    })()''')
    logga('detaljplanrutan vid befintlig: ' + repr(detaljplan_syns2))
    entreprenor_html = p.evaluate(r'''(()=>{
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
    logga('entreprenor-sektionen synliga field labels: ' + repr(entreprenor_html))
    p.screenshot(path=os.path.join(UT, 'eld_steg2.png'), full_page=True)
    ctx.close()
    b.close()


def kontroll_rivning_0162(pw):
    logga('--- 2. Rivning 0162 MENJA 6: byggnadsval rutor, karta iPhone, zip bara PDF ---')
    for namn, vp in [('rivning_byggnadsval_dator.png', {'width': 1280, 'height': 900}),
                      ('rivning_byggnadsval_iphone.png', {'width': 390, 'height': 844})]:
        b, ctx = _nytt_ctx(pw, vp)
        p = ctx.new_page()
        p.goto(BAS, wait_until='domcontentloaded', timeout=30000)
        time.sleep(1.5)
        try:
            p.evaluate('startRivning()')
        except Exception as e:
            logga('startRivning fel: ' + str(e))
            ctx.close(); b.close(); continue
        time.sleep(1)
        p.evaluate('''(()=>{
            var k = KOMMUNER.find(x=>x.kod==="0162");
            var s = document.getElementById('rv-kommun');
            if (s) { s.value = k.namn; s.dispatchEvent(new Event('change')); }
        })()''')
        time.sleep(2)
        p.fill('#rv-trakt', 'MENJA')
        p.fill('#rv-block', '')
        p.fill('#rv-enhet', '6')
        p.click('#rv-btn-sok')
        time.sleep(5)
        p.wait_for_selector('#rvp2', state='visible', timeout=60000)
        time.sleep(3)
        p.screenshot(path=os.path.join(UT, namn), full_page=True)
        if 'iphone' in namn:
            karta_bbox = p.evaluate(r'''(()=>{
                var m = document.querySelector('#rv-karta, .rv-karta, #rv-map, #rv-leaflet');
                if (!m) return null;
                var r = m.getBoundingClientRect();
                return {w: r.width, h: r.height, visible: m.offsetParent !== null};
            })()''')
            logga('iphone karta-info: ' + repr(karta_bbox))
        html = p.evaluate(r'''(()=>{
            var h = document.getElementById('rv-byggval') || document.querySelector('#rvp2 .byggval-grid');
            return h ? h.outerHTML.substring(0, 2000) : '';
        })()''')
        with open(os.path.join(UT, 'rivning_byggnadsval_%s.html' % ('iphone' if 'iphone' in namn else 'dator')), 'w') as f:
            f.write(html or '')
        text = p.evaluate(r'''(()=>{
            var all = document.querySelectorAll('#rvp2 *');
            for (var i=0; i<all.length; i++) {
                var t = (all[i].innerText || '').trim();
                if (t.indexOf('Vald byggnad att riva') !== -1 && all[i].offsetParent !== null) {
                    return t;
                }
            }
            return '';
        })()''')
        logga('vald-byggnad-text initial: ' + repr(text))
        ctx.close()
        b.close()


def kontroll_eldstad_0160_zip():
    logga('--- 3. Eldstad 0160 zip: inga .png bland arcnames ---')
    p = os.path.join(os.path.dirname(UT), '0162', 'paket.zip')
    if os.path.exists(p):
        with zipfile.ZipFile(p) as z:
            namn = z.namelist()
            logga('0162 arcnames: ' + repr(namn))
            png = [n for n in namn if n.lower().endswith('.png')]
            logga('0162 .png: ' + repr(png))


if __name__ == '__main__':
    with sync_playwright() as pw:
        try:
            kontroll_startsida(pw)
        except Exception as e:
            logga('kontroll_startsida FEL: ' + str(e))
        try:
            kontroll_montor_404(pw)
        except Exception as e:
            logga('kontroll_montor_404 FEL: ' + str(e))
        try:
            kontroll_eldstad_0160_steg2(pw)
        except Exception as e:
            logga('kontroll_eldstad_0160_steg2 FEL: ' + str(e))
        try:
            kontroll_rivning_0162(pw)
        except Exception as e:
            logga('kontroll_rivning_0162 FEL: ' + str(e))
    try:
        kontroll_eldstad_0160_zip()
    except Exception as e:
        logga('kontroll_zip FEL: ' + str(e))
    with open(os.path.join(UT, 'logg.txt'), 'w') as f:
        f.write('\n'.join(LOG))
    print('KLART')
