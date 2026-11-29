'''Session 414: bilder for steg 4 panel (dator och iPhone, mitt och nocklinje).

Anvander /api/eldstad/fasad_forhandsvisning med riktigt polygon (byggnad
12,4 x 8,7 m, SWEREF99 lokala koordinater), satter meta pa panelen
direkt och tar screenshots.'''
import json
import os
import sys

from playwright.sync_api import sync_playwright

_URL = 'http://localhost:8000'
_HERE = os.path.dirname(os.path.abspath(__file__))

_POLY = [[100000.0, 200000.0], [100012.4, 200000.0],
         [100012.4, 200008.7], [100000.0, 200008.7]]


def _fetch_meta(placement_y, takform='sadeltak'):
    import urllib.request
    import urllib.parse
    data = urllib.parse.urlencode({
        'kommun_kod': '0160', 'beteckning': 'LAH\u00c4LL 12:9',
        'rokkanal_typ': 'befintlig',
        'polygon_json': json.dumps(_POLY),
        'placement_x': '6.2', 'placement_y': str(placement_y),
        'takform': takform, 'vagghojd_m': '2,6',
        'taklutning_grader': '27', 'skorsten_over_nock_m': '1,0',
    }).encode('utf-8')
    req = urllib.request.Request(_URL + '/api/eldstad/fasad_forhandsvisning',
                                   data=data)
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read().decode('utf-8'))


def _oppna(pw, w, h, kundflode):
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': w, 'height': h})
    p = ctx.new_page()
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': (not kundflode), 'kundflode': kundflode})))
    p.route('**/api/actions/kommunkrav/**', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'fasad_text': 'fasadritning',
                         'fasadritning_niva_per_rokkanal': {
                             'befintlig': 'kravs', 'invandig': 'kravs',
                             'utanpaliggande': 'kravs'}})))
    p.goto(_URL, wait_until='commit', timeout=60000)
    p.wait_for_load_state('domcontentloaded', timeout=60000)
    p.wait_for_timeout(600)
    return br, p


def _skott(p, meta, resp, ut, crop=None):
    p.evaluate('''(args) => {
        startEldstad();
        _KUNDFLODE = true;
        ELD_KOMMUNKRAV = {
            fasad_text: 'fasadritning',
            fasadritning_niva_per_rokkanal: {
                befintlig: 'kravs', invandig: 'kravs',
                utanpaliggande: 'kravs'}};
        document.getElementById('eldp4f').className = 'wiz-panel active';
        eldFasadStegOppnas();
        var img = document.getElementById('eld-fv-img');
        if (img) img.src = 'data:image/png;base64,' + args.png;
        _eldFasadGenomforing = {
            a_punkt_m: args.m.a_punkt_m || 0,
            orsak: args.m.genomforing_orsak,
            avstand_cc_nock_m: args.m.avstand_cc_nock_m,
            takform: args.m.takform
        };
        _eldFasadNvi = (typeof args.m.nvi_fall === 'number') ? {
            fall: args.m.nvi_fall,
            hojd: args.m.nvi_min_over_taktackning_m,
            uppfyllt: args.m.uppfyllt} : null;
        var tf = args.m.takform;
        document.querySelectorAll('#eld-tak-val .seg-btn').forEach(function(b){
            var pressed = b.getAttribute('data-value') === tf;
            b.setAttribute('aria-pressed', pressed ? 'true' : 'false');
            if (pressed) b.classList.add('active'); else b.classList.remove('active');
        });
        _eldFasadUppdateraRadtexter();
    }''', {'png': resp['png_base64'],
           'm': dict(meta, takform='sadeltak')})
    p.wait_for_timeout(300)
    if crop is not None:
        p.locator('#eldp4f').screenshot(path=ut)
    else:
        p.screenshot(path=ut, full_page=True)


def main():
    scenarios = [
        ('mitt', 2.5),
        ('nocklinje', 4.35),
    ]
    with sync_playwright() as pw:
        for kf, sz, label in (
            (True, (1440, 900), 'dator'),
            (True, (390, 844), 'iphone'),
        ):
            br, p = _oppna(pw, sz[0], sz[1], kf)
            try:
                for namn, py in scenarios:
                    resp = _fetch_meta(py)
                    m = resp['meta']
                    ut = os.path.join(_HERE,
                                       'steg4_%s_%s_panel.png' % (label, namn))
                    _skott(p, m, resp, ut, crop=True)
                    print('WROTE', ut)
            finally:
                br.close()


if __name__ == '__main__':
    main()
