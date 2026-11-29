'''ADC 523: Playwright kor hela kundflodet (KUNDFLODE=1) mot lokalt API,
eldstad utan vikt, invandig rokkanal. Tar skarmbild av sista steget pa
dator (1440x900) och iPhone (390x844), samt skarmbild av steg 2 pa dator
som visar att ingen uppladdning av konstruktionshandling finns dar.
'''
import json
import os
import sys
import time

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from playwright.sync_api import sync_playwright

_URL = 'http://127.0.0.1:8000'
_SHOT = HAR

_PILOT = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                            'pilotkod_e2e.txt')).read().strip()


def _mocka(page):
    page.route('**/unpkg.com/**', lambda r: r.fulfill(status=204, body=''))
    page.route('**/tile.openstreetmap.org/**',
               lambda r: r.fulfill(status=204, body=''))
    page.route('**/nominatim.openstreetmap.org/**',
               lambda r: r.fulfill(status=204, body=''))
    page.route('**/*.tile.openstreetmap.*',
               lambda r: r.fulfill(status=204, body=''))


def _login(page):
    page.goto(_URL + '/pilotkod.html', wait_until='domcontentloaded')
    try:
        page.fill('input[name=kod],#kod,input[type=text],input[type=password]',
                  _PILOT)
    except Exception:
        page.evaluate(
            '(k) => {\n'
            '  var i = document.querySelector(\'input\');\n'
            '  if (i) { i.value = k; i.dispatchEvent(new Event(\'input\',{bubbles:true})); }\n'
            '}', _PILOT)
    try:
        page.click('button[type=submit],button')
    except Exception:
        pass
    page.wait_for_url('**/')
    page.wait_for_function('typeof startEldstad === "function"', timeout=15000)


def _logga_in_via_api(page):
    page.goto(_URL, wait_until='domcontentloaded')
    r = page.evaluate(
        '(k) => fetch("/api/pilot/kod",{method:"POST",'
        'headers:{"Content-Type":"application/json"},'
        'body:JSON.stringify({kod:k})}).then(x => x.status)', _PILOT)
    page.goto(_URL, wait_until='domcontentloaded')
    page.wait_for_function('typeof startEldstad === "function"', timeout=15000)
    return r


def _start(page):
    page.evaluate('''() => {
      startEldstad();
      _KUNDFLODE = true;
      ELD_TUNG_ELDSTAD_KG = 400;
    }''')


def _steg1_sok(page):
    page.evaluate('''() => {
      document.getElementById('eld-kommun').value = 'T\u00e4by';
      document.getElementById('eld-trakt').value = 'LAH\u00c4LL';
      document.getElementById('eld-nummer').value = '12:9';
      nummerKoppla('eld');
    }''')
    page.click('#eld-btn-sok')
    page.wait_for_function(
        '() => document.getElementById("eld-steg1-efter-sok") && '
        '!document.getElementById("eld-steg1-efter-sok").classList.contains("hidden")',
        timeout=60000)
    page.wait_for_function(
        '() => eldData && (eldData.byggnader||[]).some(b => b.on_property)',
        timeout=30000)
    # Programmatisk val av storsta byggnaden pa fastigheten (hus)
    page.evaluate('''() => {
      if (!eldSelectedBldg) {
        var onProp = (eldData.byggnader||[])
          .map(function(b,i){return {b:b,i:i};})
          .filter(function(o){return o.b.on_property;});
        onProp.sort(function(a,b){return (b.b.area_kvm||0)-(a.b.area_kvm||0);});
        if (onProp.length) {
          _bkSelect(_BK_ELD_CFG, onProp[0].b, onProp[0].i,
                    (eldMapLayers && eldMapLayers.bldgs) ? eldMapLayers.bldgs[onProp[0].i] : null);
        }
      }
    }''')
    page.wait_for_function(
        '() => eldSelectedBldg !== null', timeout=30000)
    page.click('#eld-steg1-nasta')
    page.wait_for_function(
        '() => document.getElementById("eldp2").classList.contains("active")',
        timeout=10000)


_PDF_B64 = ('JVBERi0xLjMKJZOMi54gUmVwb3J0TGFiIEdlbmVyYXRlZCBQREYgZG9jdW1lbnQgKG9wZW5zb3VyY2UpCjE'
            'gMCBvYmoKPDwKL0YxIDIgMCBSCj4+CmVuZG9iagoyIDAgb2JqCjw8Ci9CYXNlRm9udCAvSGVsdmV0aWNhIC9FbmNvZGluZyAvV2luQW5zaUVuY29kaW5nIC9OYW1lIC9GMSAvU3VidHlwZSAvVHlwZTEgL1R5cGUgL0ZvbnQKPj4KZW5kb2JqCjMgMCBvYmoKPDwKL0NvbnRlbnRzIDcgMCBSIC9NZWRpYUJveCBbIDAgMCA1OTUuMjc1NiA4NDEuODg5OCBdIC9QYXJlbnQgNiAwIFIgL1Jlc291cmNlcyA8PAovRm9udCAxIDAgUiAvUHJvY1NldCBbIC9QREYgL1RleHQgL0ltYWdlQiAvSW1hZ2VDIC9JbWFnZUkgXQo+PiAvUm90YXRlIDAgL1RyYW5zIDw8Cgo+PiAKICAvVHlwZSAvUGFnZQo+PgplbmRvYmoKNCAwIG9iago8PAovUGFnZU1vZGUgL1VzZU5vbmUgL1BhZ2VzIDYgMCBSIC9UeXBlIC9DYXRhbG9nCj4+CmVuZG9iago1IDAgb2JqCjw8Ci9BdXRob3IgKGFub255bW91cykgL0NyZWF0aW9uRGF0ZSAoRDoyMDI2MTExMzE5MzEzMyswMScwMCcpIC9DcmVhdG9yIChhbm9ueW1vdXMpIC9LZXl3b3JkcyAoKSAvTW9kRGF0ZSAoRDoyMDI2MTExMzE5MzEzMyswMScwMCcpIC9Qcm9kdWNlciAoUmVwb3J0TGFiIFBERiBMaWJyYXJ5IC0gXChvcGVuc291cmNlXCkpIAogIC9TdWJqZWN0ICh1bnNwZWNpZmllZCkgL1RpdGxlICh1bnRpdGxlZCkgL1RyYXBwZWQgL0ZhbHNlCj4+CmVuZG9iago2IDAgb2JqCjw8Ci9Db3VudCAxIC9LaWRzIFsgMyAwIFIgXSAvVHlwZSAvUGFnZXMKPj4KZW5kb2JqCjcgMCBvYmoKPDwKL0ZpbHRlciBbIC9BU0NJSTg1RGVjb2RlIC9GbGF0ZURlY29kZSBdIC9MZW5ndGggNDc5Cj4+CnN0cmVhbQpHYXQmTV0xVSI8J0xxJzxWcUBoTEJfSDlxUUBgLydHbF5iSVBTams6bmEtY0hFO2kwLig/JE5vWVpMUl0qNEtYbXI6ZzI0MFk8bkNxVktLN2srLWQnUS1CaF8ya01canJBYSlrQUYhZ08jPFNQYjUvMjlFcVs4bk5DcWZnW0U3S0dqKy00YCtoOlYuQl5PS1YhYTYvO143ZCRTamQwOGNERkBlTTg/JzAiQz8lXTtoVUtganUxVixJLmV0XnVdRERmIVdsLDhKbjBXZWA9UWtoRE9hTCUlS0BdJSwnJy9WOlNTPltsNmorTCw1KV5mTXFnYzBqYCFscC5mJmlpOD1QZk8uVFZ0PTFcakhSXmwsLFtoKCYzMiVXSyNnTkcnMT5UUVMwMmlNajkxVS8rdCYyOidLSmJHVXJaK08tVWdjQzNOOWJCK3QjZlMmaWhDXVAvbXJsUD0vMCVTMFcsQWo8VGokK3QmNTsmMzMyP0taR1NkLVVeXUEzP2BGI2E5YiNnJjMxblNNVEJlIjthY1koUzBEdVlqOm1hOiwsXjU6KEhHNE5cQiZBLmEkaWA6M0EsP0BhRG0/azcjcFRsUilmayE6I0xocy0+bksyJy9sU146VENcKyswWVslQmB+PmVuZHN0cmVhbQplbmRvYmoKeHJlZgowIDgKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDYxIDAwMDAwIG4gCjAwMDAwMDAwOTIgMDAwMDAgbiAKMDAwMDAwMDE5OSAwMDAwMCBuIAowMDAwMDAwNDAyIDAwMDAwIG4gCjAwMDAwMDA0NzAgMDAwMDAgbiAKMDAwMDAwMDczMSAwMDAwMCBuIAowMDAwMDAwNzkwIDAwMDAwIG4gCnRyYWlsZXIKPDwKL0lEIApbPDE4MzFmNzFlYmYwZjhhMmU2MDUxNGVhM2E4OTE3YWQwPjwxODMxZjcxZWJmMGY4YTJlNjA1MTRlYTNhODkxN2FkMD5dCiUgUmVwb3J0TGFiIGdlbmVyYXRlZCBQREYgZG9jdW1lbnQgLS0gZGlnZXN0IChvcGVuc291cmNlKQoKL0luZm8gNSAwIFIKL1Jvb3QgNCAwIFIKL1NpemUgOAo+PgpzdGFydHhyZWYKMTM1OQolJUVPRgo=')


def _steg2_fyll(page):
    page.evaluate('''() => {
      eldManualMode();
      document.getElementById('eld-typ').value = 'braskamin';
      document.getElementById('eld-tillverkare').value = 'Testtillverkare';
      document.getElementById('eld-modell').value = 'Testmodell';
      if (document.getElementById('eld-typ-produkt'))
        document.getElementById('eld-typ-produkt').value = 'braskamin';
      document.getElementById('eld-effekt').value = '7.0';
      document.getElementById('eld-rokgas-temp').value = '300';
      document.getElementById('eld-verkningsgrad').value = '82';
      // Lamnar eld-vikt TOM — det ar det hela poangen
      document.getElementById('eld-vikt').value = '';
      eldUpdateKonstruktionshandling();
      var rokkRadio = document.querySelector('input[name=rokkanal][value=invandig]');
      if (rokkRadio) { rokkRadio.checked = true; eldUpdateRokkanal(); }
      // Barande konstruktion
      var bk = document.getElementById('eld-barande-konstruktion');
      if (bk) { bk.value = 'betongplatta'; eldUpdateBarande(); }
      // Forbranningsluft
      var fb = document.getElementById('eld-forbranningsluft');
      if (fb) { fb.value = 'rumsluft'; eldUpdateForbrann(); }
      // Rokror
      var r150 = document.querySelector('#eld-rokror-seg .seg-btn[data-value="150"]');
      if (r150) r150.click();
      // Skorsten: valj NVI 3000 i registret (sk)
      skManualMode();
      document.getElementById('eld-sk-tillverkare').value = 'NVI';
      document.getElementById('eld-sk-modell').value = 'NVI 3000';
      document.getElementById('eld-sk-produkt-id').value = '5d2268ef-2d06-467a-b86d-269decc8b6a1';
      document.getElementById('eld-sk-inner-diam').value = '150';
      document.getElementById('eld-sk-max-temp').value = '450';
    }''')
    page.evaluate('''() => {
      var mf = document.getElementById('eld-montor-firma');
      if (mf) { mf.value = 'Testfirma AB'; mf.dispatchEvent(new Event('input',{bubbles:true})); }
    }''')
    # Ladda upp DoP PDF for eldstaden (kravs server-side)
    _fake_fil(page, '#eld-dop-eldstad', 'dop_eldstad.pdf', _PDF_B64)


def _fake_fil(page, selector, name, data_b64):
    page.evaluate(
        '(args) => {\n'
        '  var el = document.querySelector(args.sel);\n'
        '  var bytes = Uint8Array.from(atob(args.b64), c => c.charCodeAt(0));\n'
        '  var f = new File([bytes], args.name, {type:"application/pdf"});\n'
        '  var dt = new DataTransfer(); dt.items.add(f);\n'
        '  el.files = dt.files;\n'
        '  el.dispatchEvent(new Event("change",{bubbles:true}));\n'
        '}', {'sel': selector, 'name': name, 'b64': data_b64})


def _steg3_placera(page):
    # Vanta pa att ELD_KOMMUNKRAV hinner laddas sa eldFasadStegAktivt() blir sann
    page.wait_for_function(
        '() => ELD_KOMMUNKRAV && ELD_KOMMUNKRAV.fasadritning_niva_per_rokkanal',
        timeout=15000)
    # KLICKA pa Nasta-knappen i steg 2 (riktig knapp)
    page.locator('#eldp2 button.btn-primary').last.click()
    page.wait_for_function(
        '() => document.getElementById("eldp3").classList.contains("active")',
        timeout=15000)
    page.wait_for_function('() => eldLocalCoords !== null', timeout=15000)
    page.evaluate('''() => {
      var cx = 1.40, cy = 10.00;
      eldPlacement = {x: cx, y: cy};
      eldRiktningGrad = null;
      if (typeof eldAutoRiktning === 'function')
        eldRiktningGrad = eldAutoRiktning(cx, cy);
      if (typeof eldDrawCanvas === 'function') eldDrawCanvas();
      if (typeof _eldUppdateraNaraVagg === 'function') _eldUppdateraNaraVagg();
      if (typeof _eldSetInnervFinns === 'function') _eldSetInnervFinns('nej');
      if (typeof eldZonerUppdateraGenKnapp === 'function') eldZonerUppdateraGenKnapp();
      var genBtn = document.getElementById('eld-btn-gen');
      if (genBtn) genBtn.disabled = false;
    }''')
    # KLICKA pa Nasta-knappen i steg 3 (riktig knapp)
    page.click('#eld-btn-gen')
    page.wait_for_function(
        '() => document.getElementById("eldp4f").classList.contains("active")',
        timeout=15000)


def _steg4_fasad(page):
    page.wait_for_function(
        '() => document.getElementById("eldp4f").classList.contains("active")',
        timeout=15000)
    page.evaluate('''() => {
      var bt = document.querySelector('#eld-takform-grid .takform-card[data-value="sadeltak"]');
      if (bt) eldTakformSelect('sadeltak', bt);
      var vh = document.getElementById('eld-vagghojd-m');
      if (vh) { vh.value = '2,7'; vh.dispatchEvent(new Event('input',{bubbles:true})); }
      var tl = document.getElementById('eld-taklutning-grader');
      if (tl) { tl.value = '27'; tl.dispatchEvent(new Event('input',{bubbles:true})); }
      if (typeof _eldFasadUppdateraApunktOchCc === 'function')
        _eldFasadUppdateraApunktOchCc();
    }''')
    # KLICKA pa Nasta-knappen i fasadsteget (riktig knapp)
    page.click('#eld-btn-fasad-next')


def _vanta_slut(page):
    page.wait_for_function(
        '() => document.getElementById("eldp4").classList.contains("active")',
        timeout=120000)
    page.wait_for_function(
        '() => {var b=document.getElementById("eld-banner-konstruktion");'
        'return b && !b.classList.contains("hidden") && b.textContent.length>0;}',
        timeout=30000)


def _kundflode_falt(page):
    # Satt KOMMUN_KOD overskrivning for Taby (tillslags inte via dropdown efter startEldstad?)
    page.evaluate('''() => {
      var sel = document.getElementById('eld-kommun');
      if (sel && sel.options.length === 0) {
        // Finns inte i en vanlig dropdown — satt mot direkta koden via API-call
      }
    }''')


def _kor(page, w, h):
    page.set_viewport_size({'width': w, 'height': h})
    page.on('console', lambda m: print('[js]', m.type, m.text))
    page.on('pageerror', lambda e: print('[jserr]', e))
    _mocka(page)
    _logga_in_via_api(page)
    _start(page)
    _kundflode_falt(page)
    _steg1_sok(page)
    _steg2_fyll(page)
    _steg3_placera(page)
    _steg4_fasad(page)
    _vanta_slut(page)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)

        # DATOR 1440x900
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        _kor(page, 1440, 900)
        page.screenshot(path=os.path.join(_SHOT, 'banner_dator.png'),
                        full_page=True)
        print('skrev banner_dator.png')
        ctx.close()

        # IPHONE 390x844
        ctx = br.new_context(viewport={'width': 390, 'height': 844})
        page = ctx.new_page()
        _kor(page, 390, 844)
        page.screenshot(path=os.path.join(_SHOT, 'banner_iphone.png'),
                        full_page=True)
        print('skrev banner_iphone.png')
        ctx.close()

        # STEG2 DATOR 1440x900 — ga bara till steg 2 (ingen generate)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        page.set_viewport_size({'width': 1440, 'height': 900})
        _mocka(page)
        _logga_in_via_api(page)
        _start(page)
        _steg1_sok(page)
        _steg2_fyll(page)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(_SHOT, 'steg2_dator.png'),
                        full_page=True)
        print('skrev steg2_dator.png')
        ctx.close()

        br.close()


if __name__ == '__main__':
    main()
