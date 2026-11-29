'''Session 668: ta tva skarmbilder (390 px) av fasadforhandsvisningen.
Forsta: ny skorsten over nock (mynningsrad dold).
Andra: ny skorsten under nock (mynningsrad synlig).'''
import json
import os
from playwright.sync_api import sync_playwright
from startklart.rules.fasad_text import bygg_fasad_texter

ROT = os.path.dirname(os.path.abspath(__file__))
URL = 'http://localhost:8000'
POLY = [[100000.0, 200000.0], [100012.4, 200000.0],
        [100012.4, 200008.7], [100000.0, 200008.7]]


def _ta_bild(pw, filnamn, topp, nock, taklutning):
    texter = bygg_fasad_texter('invandig', 1.2, 2, topp, nock)
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': 390, 'height': 1200})
    p = ctx.new_page()
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': True})))
    p.route('**/api/actions/kommunkrav/**', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({
            'fasad_text': 'fasadritning',
            'fasadritning_niva_per_rokkanal': {
                'befintlig': 'kravs', 'invandig': 'kravs',
                'utanpaliggande': 'kravs'}})))
    p.goto(URL, wait_until='networkidle')
    p.evaluate('(args) => {'
               ' startEldstad();'
               ' _KUNDFLODE = true;'
               ' ELD_KOMMUNKRAV = {'
               '  fasad_text: \'fasadritning\','
               '  fasadritning_niva_per_rokkanal: {'
               '   befintlig: \'kravs\', invandig: \'kravs\','
               '   utanpaliggande: \'kravs\'}};'
               ' window.eldData = { byggnader: [{'
               '  _idx: 0, on_property: true, area_kvm: 100,'
               '  coords_sweref: ' + json.dumps(POLY) + ' }] };'
               ' window.eldSelectedBldg = window.eldData.byggnader[0];'
               ' window.eldPlacement = { x: 6.0, y: 4.0 };'
               ' document.getElementById(\'eld-trakt\').value = \'LAHALL\';'
               ' document.getElementById(\'eld-block\').value = \'12\';'
               ' document.getElementById(\'eld-enhet\').value = \'9\';'
               ' document.getElementById(\'eld-kommun\').value = \'T\u00e4by\';'
               ' document.getElementById(\'eld-taklutning-grader\').value = args.lutn;'
               ' var radios = document.querySelectorAll(\'input[name="rokkanal"]\');'
               ' for (var r of radios) { if (r.value === \'invandig\') r.checked = true; }'
               ' document.getElementById(\'eldp4f\').className = \'wiz-panel active\';'
               ' eldFasadStegOppnas();'
               '}', {'lutn': taklutning})
    try:
        p.wait_for_function(
            "() => { var i = document.getElementById('eld-fv-img'); "
            "return !!(i && i.complete && i.naturalWidth > 0); }",
            timeout=15000)
        p.evaluate('(args) => {'
                   ' _eldFasadJust = { vagghojd:false, taklutning:false,'
                   '  nockhojd:false, skorsten:true, skorstenbredd:false };'
                   ' _eldFasadNvi = { fall:2, hojd:1.2, topp:args.topp,'
                   '  nock:args.nock, uppfyllt:' + (
                       'false' if topp < nock else 'true') + ', motivering:null };'
                   ' _eldFasadTexter = args.texter;'
                   ' _eldFasadVisaSkorstenVarning();'
                   '}', {'topp': topp, 'nock': nock, 'texter': texter})
        p.wait_for_timeout(500)
        info = p.evaluate("() => { var e=document.getElementById('eld-skorsten-monterings-rad');"
                          " var n=document.getElementById('eld-nockhojd-rad');"
                          " return {mynning: e ? {text:(e.textContent||'').trim(), synlig: e.style.display!=='none'} : null,"
                          " nock: n ? (n.textContent||'').trim() : null}; }")
        print(filnamn, json.dumps(info, ensure_ascii=False))
        p.screenshot(path=os.path.join(ROT, filnamn), full_page=True)
    finally:
        br.close()


if __name__ == '__main__':
    with sync_playwright() as pw:
        _ta_bild(pw, 'fasad_over_nock.png', topp=4.2, nock=4.0, taklutning='10')
        _ta_bild(pw, 'fasad_under_nock.png', topp=3.5, nock=4.0, taklutning='45')
