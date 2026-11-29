'''Session 480 - visa partiell klippning + skapa planritnings-PDF via
generators-API, verifiera att innervagg inte lamnar inre polygonen.'''
import json
import os

from playwright.sync_api import sync_playwright
from shapely.geometry import LineString, Polygon

from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus_pdf,
    _hitta_innervagg_linje,
)
from startklart.rules.placering_zoner import (
    inre_poly,
    klipp_segment_till_inre,
    innervagg_segment,
)

URL = 'http://localhost:8000'
OUT = '/Users/max/StartKlart/output/e2e_480'
os.makedirs(OUT, exist_ok=True)

LAHALL = [[0.0, 0.0], [10.6, 0.0], [10.6, 13.7], [0.0, 13.7]]


def kor_pw(placement, sidor, rg, filnamn=None):
    '''Partiell klippning: eldstad vid kant - segment ska klippas vid
    inre linjen i stallet for att forsvinna helt.'''
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 1440, 'height': 900})
        p = ctx.new_page()
        p.route('**/api/mejl/status', lambda route: route.fulfill(
            status=200, content_type='application/json',
            body=json.dumps({'aktiv': False, 'kundflode': True})))
        p.goto(URL, wait_until='networkidle')
        p.evaluate(
            '(a) => {\n'
            '  startEldstad();\n'
            '  _KUNDFLODE = true;\n'
            '  eldLocalCoords = a.poly;\n'
            '  eldInnerCoords = _eldPolygonInat(a.poly, ELD_INRE_LINJE_M);\n'
            '  eldBW = 10.6; eldBH = 13.7;\n'
            '  eldScale = 40; eldOffX = 40; eldOffY = 40;\n'
            '  eldPlacement = { x: a.px, y: a.py };\n'
            '  eldRiktningGrad = a.rg;\n'
            '  eldRiktningManual = a.rg !== null;\n'
            '  eldZonerSvar = { innervagg_finns:"ja", sidor: a.sidor,\n'
            '                   brannbar:"nej" };\n'
            '  eldWizStep(3); eldDrawCanvas(); eldZonerRender();\n'
            '}',
            {'poly': LAHALL, 'px': placement[0], 'py': placement[1],
             'rg': rg, 'sidor': sidor})
        p.wait_for_timeout(200)
        resultat = p.evaluate(
            '(sidor) => {\n'
            '  var rg = _eldRiktningForMatning(eldPlacement.x,\n'
            '                                  eldPlacement.y, eldRiktningGrad);\n'
            '  return sidor.map(function(s) {\n'
            '    var seg = _eldInnervaggSegment(eldPlacement.x,\n'
            '                                   eldPlacement.y, rg, s);\n'
            '    var subs = _eldKlippSegmentTillInre(seg.x0, seg.y0,\n'
            '                                        seg.x1, seg.y1);\n'
            '    var alla_inne = subs.every(function(sub) {\n'
            '      return eldPtInInner(sub[0], sub[1])\n'
            '          && eldPtInInner(sub[2], sub[3]);\n'
            '    });\n'
            '    return { sida: s, nominal: [seg.x0, seg.y0, seg.x1, seg.y1],\n'
            '             subs: subs, alla_inne: alla_inne };\n'
            '  });\n'
            '}', sidor)
        if filnamn:
            p.screenshot(path=os.path.join(OUT, filnamn), full_page=False)
        br.close()
        return resultat


def planritning_pdf():
    poly = Polygon(LAHALL)
    vgs = {'innervagg_finns': 'ja',
           'sidor': ['vanster'],
           'brannbar': 'nej',
           'riktning_grad': 0.0}
    out_pdf = os.path.join(OUT, 'planritning.pdf')
    generate_planritning_inomhus_pdf(
        poly, object_pos_m=(3.0, 0.9), trakt='LAHALL', block='12',
        enhet='9', output_path=out_pdf, rumsnamn='Vardagsrum',
        vaggsvar=vgs)
    inner = inre_poly(poly)
    res = _hitta_innervagg_linje(3.0, 0.9, 0.0, 'vanster', inner)
    if res is None:
        return {'pdf': out_pdf, 'inner_wall_line': None}
    line, is_normal = res
    covers = inner.buffer(1e-7).covers(line)
    return {'pdf': out_pdf,
            'linje_langd': line.length,
            'is_normal': is_normal,
            'inner_covers': covers}


def partiell_fall():
    poly = Polygon(LAHALL)
    inner = inre_poly(poly)
    seg = innervagg_segment(0.9, 7.0, 0.0, 'vanster')
    nx0, ny0, nx1, ny1 = seg[0], seg[1], seg[2], seg[3]
    klipp = klipp_segment_till_inre(nx0, ny0, nx1, ny1, inner)
    return {'nominal': [nx0, ny0, nx1, ny1], 'klipp': klipp,
            'alla_inne': all(inner.buffer(1e-7).covers(LineString(
                [(s[0], s[1]), (s[2], s[3])])) for s in klipp)}


def main():
    pw_extrem = kor_pw((3.0, 0.9), ['vanster'], 0.0)
    pw_partiell = kor_pw((0.9, 7.0), ['vanster'], 0.0)
    pdf_info = planritning_pdf()
    srv_partiell = partiell_fall()
    print(json.dumps({
        'pw_extrem_dator': pw_extrem,
        'pw_partiell_dator': pw_partiell,
        'pdf': pdf_info,
        'server_klipp_partiell': srv_partiell,
    }, indent=2, default=str))


if __name__ == '__main__':
    main()
