'''Extra 3: Rivning 0117 MARGRETELUND 13:4 (lov, inom detaljplan).
Kollar att Guide_rivning.pdf ar forst i zip.
'''
import io
import os
import sys
import zipfile

from playwright.sync_api import sync_playwright

HAR = os.path.dirname(os.path.abspath(__file__))
BAS = 'https://startklart.ai'


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, channel='chrome',
                                args=['--no-proxy-server'])
        ctx = br.new_context(viewport={'width': 1600, 'height': 1200})
        p = ctx.new_page()
        p.goto(BAS, wait_until='domcontentloaded')
        p.wait_for_timeout(500)
        p.wait_for_selector('#pilot-grid button')
        knappar = p.query_selector_all('#pilot-grid button')
        for b in knappar:
            if 'Rivning' in (b.text_content() or ''):
                b.click()
                break
        p.wait_for_selector('#view-rivning:not(.hidden)')
        p.wait_for_selector('#rv-pilot-info:not(.hidden)')

        p.select_option('#rv-kommun', label='Österåker')
        p.fill('#rv-trakt', 'MARGRETELUND')
        p.fill('#rv-block', '13')
        p.fill('#rv-enhet', '4')
        p.click('#btn-sok')
        p.wait_for_selector('#wp2.active', timeout=60000)
        p.wait_for_function(
            "!document.getElementById('rv-ortofoto-laddning')",
            timeout=60000)
        p.wait_for_timeout(500)

        valt = p.evaluate("""() => {
          if (!window.rvData || !rvData.byggnader) return 'ingen';
          var idx = -1;
          for (var i=0;i<rvData.byggnader.length;i++) {
            if (rvData.byggnader[i].on_property) { idx = i; break; }
          }
          if (idx<0) return 'ingen on_property';
          selectBuilding(rvData.byggnader[idx], idx, rvLayers.bldgs[idx]);
          return 'valt idx='+idx;
        }""")
        print('byggnadsklick:', valt)

        p.wait_for_selector('#btn-map-next:not([disabled])', timeout=10000)
        p.click('#btn-map-next')
        p.wait_for_selector('#wp3.active')
        p.wait_for_timeout(400)
        # inom detaljplan default = checked -> lov; kolla banner
        banner = p.evaluate(
            "document.querySelector('#result-banner .rb-title').textContent")
        print('bedomning:', banner)
        p.click('#btn-rv-next')
        p.wait_for_selector('#wpm.active')
        p.wait_for_timeout(300)
        for k in ['asbest','pcb','bly','kvicksilver','koldmedier',
                  'impregnerat_tra','tjarpapp','elektronik','oljetank','ovrigt']:
            p.evaluate(
                "k => {var sel='.seg-btn[data-k=\"'+k+'\"][data-value=\"Nej\"]';"
                "var b=document.querySelector(sel);if(b){b.click();}}", k)
        p.wait_for_timeout(300)
        p.evaluate(
            "() => {var b=document.querySelector('#wpm button.btn-primary');"
            "if(b) b.click();}")
        p.wait_for_timeout(500)
        p.wait_for_selector('#btn-gen', timeout=10000)
        with p.expect_response(
                lambda r: '/api/generate/rivning_zip' in r.url
                and r.request.method == 'POST', timeout=120000) as rzip:
            p.click('#btn-gen')
        resp = rzip.value
        zip_body = resp.json() if resp.ok else None
        print('zip response:', zip_body)
        p.wait_for_function(
            "!document.getElementById('rv-zip-link').classList.contains('hidden')",
            timeout=30000)
        zip_href = p.evaluate(
            "document.getElementById('rv-zip-link').getAttribute('href')")
        res = ctx.request.get(zip_href)
        data = res.body()
        with open(os.path.join(HAR, 'paket_0117.zip'), 'wb') as f:
            f.write(data)
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            namn = z.namelist()
        print('zip bytes:', len(data), 'namn:', namn)
        print('forsta filen:', namn[0] if namn else '-')
        br.close()
    return 0


if __name__ == '__main__':
    sys.exit(main())
