'''Extra 1: Rivning 0162 MENJA 6 via webbgranssnittet.
Fangar: pilot_rivning.png (pilotruta med BankID), laddning_0162.png
(innan flygbild svar), kartsteg_0162.png (med flygbild),
kartsteg_0162_vald.png (byggnad vald/rod), sista_sidan.png (handlingar).
Rapporterar zip-storlek i kB och pilotrutans text.
'''
import os
import sys
import time

from playwright.sync_api import sync_playwright

HAR = os.path.dirname(os.path.abspath(__file__))
BAS = 'https://startklart.ai'
MAPP = HAR
LADDNING_FORDR = 150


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
        rivn = None
        for b in knappar:
            if 'Rivning' in (b.text_content() or ''):
                rivn = b
                break
        if not rivn:
            print('FEL: hittar inte Rivning-kort')
            br.close()
            return 1
        rivn.click()
        p.wait_for_selector('#view-rivning:not(.hidden)')
        p.wait_for_selector('#rv-pilot-info:not(.hidden)')
        pilottext = p.evaluate(
            "document.querySelector('#rv-pilot-info p').textContent")
        print('rv-pilot-info text:', repr(pilottext))
        p.screenshot(path=os.path.join(MAPP, 'pilot_rivning.png'),
                     full_page=False)

        # Steg 1 Fastighet
        p.select_option('#rv-kommun', label='Danderyd')
        p.fill('#rv-trakt', 'MENJA')
        p.fill('#rv-block', '')
        p.fill('#rv-enhet', '6')

        # Starta sok och ta laddning_0162.png direkt efter steg 2 syns
        # route ortofoto for att fordroja svaret sa laddningsrutan hinner synas
        def _ortofoto_route(route):
            time.sleep(LADDNING_FORDR / 1000.0)
            route.continue_()
        p.route('**/ortofoto*', _ortofoto_route)

        p.click('#btn-sok')
        p.wait_for_selector('#wp2.active', timeout=30000)
        # kort fordrojning sa laddning hinner renderas
        p.wait_for_timeout(80)
        p.screenshot(path=os.path.join(MAPP, 'laddning_0162.png'),
                     full_page=False)
        laddning_syns = p.evaluate(
            "!!document.getElementById('rv-ortofoto-laddning')")
        print('rv-ortofoto-laddning syns efter 80 ms:', laddning_syns)

        # vanta tills flygbilden laddat (laddningsrutan borta)
        p.wait_for_function(
            "!document.getElementById('rv-ortofoto-laddning')",
            timeout=60000)
        p.wait_for_timeout(600)
        p.screenshot(path=os.path.join(MAPP, 'kartsteg_0162.png'),
                     full_page=False)

        # klick byggnad -> rod via Leaflet-API
        resultat = p.evaluate("""() => {
          if (!window.rvData || !rvData.byggnader) return {status:'ingen rvData'};
          var idx = -1;
          for (var i=0;i<rvData.byggnader.length;i++) {
            if (rvData.byggnader[i].on_property) { idx = i; break; }
          }
          if (idx < 0) return {status:'inga byggnader on_property'};
          selectBuilding(rvData.byggnader[idx], idx, rvLayers.bldgs[idx]);
          var poly = rvLayers.bldgs[idx];
          var el = poly._path;
          return {status:'valt', idx: idx,
                  fill: el ? el.getAttribute('fill') : null,
                  stroke: el ? el.getAttribute('stroke') : null,
                  on_antal: rvData.byggnader.filter(function(b){return b.on_property;}).length};
        }""")
        print('byggnadsklick:', resultat)
        p.wait_for_timeout(600)
        card_syns = p.evaluate(
            "document.getElementById('selected-bldg-card').classList.contains('show')")
        print('selected-bldg-card show:', card_syns)
        p.screenshot(path=os.path.join(MAPP, 'kartsteg_0162_vald.png'),
                     full_page=False)

        # Nasta till bedomning
        p.wait_for_selector('#btn-map-next:not([disabled])', timeout=10000)
        p.click('#btn-map-next')
        p.wait_for_selector('#wp3.active')
        p.wait_for_timeout(300)
        # Material-steg: Nej pa alla
        p.click('#btn-rv-next')
        p.wait_for_selector('#wpm.active')
        p.wait_for_timeout(300)
        for k in ['asbest','pcb','bly','kvicksilver','koldmedier',
                  'impregnerat_tra','tjarpapp','elektronik','oljetank','ovrigt']:
            p.evaluate(
                "k => {var sel='.seg-btn[data-k=\"'+k+'\"][data-value=\"Nej\"]';"
                "var b=document.querySelector(sel);if(b){b.click();}}", k)
        p.wait_for_timeout(300)
        # klicka Nasta i materialsteget -> steg 5 (Bilder/foton)
        p.evaluate(
            "() => {var b=document.querySelector('#wpm button.btn-primary');"
            "if(b) b.click();}")
        p.wait_for_timeout(500)
        # Steg 4 Bilder - klicka Generera handlingar (btn-gen)
        p.wait_for_selector('#btn-gen', timeout=10000)
        with p.expect_response(
                lambda r: '/api/generate/rivning_zip' in r.url
                and r.request.method == 'POST', timeout=120000) as rzip:
            p.click('#btn-gen')
        resp = rzip.value
        zip_body = resp.json() if resp.ok else None
        print('zip response:', zip_body)
        p.wait_for_timeout(1000)
        # vanta pa att rv-zip-info syns
        p.wait_for_function(
            "!document.getElementById('rv-zip-link').classList.contains('hidden')",
            timeout=30000)
        p.screenshot(path=os.path.join(MAPP, 'sista_sidan_0162.png'),
                     full_page=True)
        info_text = p.evaluate(
            "document.getElementById('rv-zip-info').textContent")
        print('rv-zip-info text:', info_text)
        # last ned zip for att se storlek
        zip_href = p.evaluate(
            "document.getElementById('rv-zip-link').getAttribute('href')")
        print('zip_href:', zip_href)
        # ladda via requests under samma ctx
        if zip_href:
            api_req = ctx.request
            res = api_req.get(zip_href)
            if not res.ok:
                print('zip GET status:', res.status)
            else:
                data = res.body()
                with open(os.path.join(MAPP, 'paket_0162.zip'), 'wb') as f:
                    f.write(data)
                print('zip storlek bytes:', len(data), 'kB:',
                      round(len(data)/1024, 1))

        # kolla text pa sista sidan: 'kommunens e-tjanst'
        hela_text = p.evaluate('document.body.innerText')
        har_etjanst = 'kommunens e-tj' in hela_text
        print('innehaller kommunens e-tj:', har_etjanst)
        br.close()
    return 0


if __name__ == '__main__':
    sys.exit(main())
