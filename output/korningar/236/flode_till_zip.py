# -*- coding: utf-8 -*-
'''Session 236 NK: ga vidare i rivningsflodet till nedladdningen.'''
import os
import sys
from playwright.sync_api import sync_playwright

URL = 'http://localhost:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1280, 'height': 900})
        page = ctx.new_page()
        page.on('pageerror', lambda e: print('PAGEERROR', str(e)))
        page.goto(URL, wait_until='domcontentloaded', timeout=60000)
        page.wait_for_timeout(400)
        page.evaluate('''() => {
            startRivning();
            document.getElementById('rv-kommun').value = '\u00d6ster\u00e5ker';
            document.getElementById('rv-trakt').value = 'MARGRETELUND';
            document.getElementById('rv-block').value = '13';
            document.getElementById('rv-enhet').value = '4';
            rvSearch();
        }''')
        page.wait_for_selector('#wp2.active', timeout=60000)
        page.wait_for_timeout(2000)
        res = page.evaluate('''() => {
            var byggs = rvData.byggnader;
            var i = 0;
            for (var k = 0; k < byggs.length; k++) {
                if (byggs[k].on_property) { i = k; break; }
            }
            selectBuilding(byggs[i], i, rvLayers.bldgs[i]);
            wizStep(3);
            renderBedomning();
            wizStep(4);
            doGenerate();
            return {valdByggnad: byggs[i].andamal, idx: i};
        }''')
        print('Vald byggnad:', res)
        page.wait_for_selector('#wp5.active', timeout=120000)
        page.wait_for_selector('#rv-zip-link:not(.hidden)', timeout=180000)
        page.wait_for_timeout(1500)
        zip_data = page.evaluate('''() => {
            var zip = document.getElementById('rv-zip-link');
            var info = document.getElementById('rv-zip-info');
            return {
                href: zip.getAttribute('href'),
                hidden: zip.classList.contains('hidden'),
                info: info ? info.textContent : '',
            };
        }''')
        print('ZIP:', zip_data)
        out = os.path.join(UT, 'rivning_handlingar.png')
        page.screenshot(path=out, full_page=True)
        print('skrev', out)
        br.close()


if __name__ == '__main__':
    sys.exit(main())
