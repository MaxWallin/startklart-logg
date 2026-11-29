import os
import sys

from playwright.sync_api import sync_playwright


OUT = '/Users/max/StartKlart/output/e2e_408'
URL = 'http://localhost:8000'

SETUP_JS = r'''() => {
    startEldstad();
    _KUNDFLODE = true;
    ELD_KOMMUNKRAV = {
        fasad_text: 'fasadritning',
        fasadritning_niva_per_rokkanal: {
            befintlig: 'kravs', invandig: 'kravs',
            utanpaliggande: 'kravs'}};
    eldData = {byggnader: [{on_property: true, area_kvm: 100,
        coords_sweref: [[100000,200000],[100012.4,200000],
            [100012.4,200008.7],[100000,200008.7]], center:[0,0]}]};
    eldPlacement = {x: 6.2, y: 4.35};
    document.getElementById('eld-trakt').value = 'LAHALL';
    document.getElementById('eld-block').value = '12';
    document.getElementById('eld-enhet').value = '9';
    document.getElementById('eld-kommun').value = 'T\u00e4by';
    var r = document.querySelector('input[name="rokkanal"][value="befintlig"]');
    if (r) r.checked = true;
    document.getElementById('eld-vagghojd-m').value = '2,75';
    var vhR = document.getElementById('eld-vagghojd-r');
    if (vhR) vhR.value = '2.75';
    document.getElementById('eld-nockhojd-m').value = '4,92';
    var nhR = document.getElementById('eld-nockhojd-r');
    if (nhR) nhR.value = '4.92';
    eldWizStep(4);
}'''


def kor(size, suffix):
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel='chrome', headless=True)
        ctx = b.new_context(viewport={'width': size[0], 'height': size[1]})
        p = ctx.new_page()
        p.goto(URL, wait_until='domcontentloaded', timeout=60000)
        p.wait_for_load_state('load', timeout=30000)
        p.evaluate(SETUP_JS)
        p.wait_for_timeout(2500)
        path = os.path.join(OUT, 'fasadsteg_' + suffix + '.png')
        p.screenshot(path=path, full_page=False)
        print('ok:', path)
        b.close()


if __name__ == '__main__':
    kor((1440, 900), 'dator')
    kor((390, 844), 'iphone')
