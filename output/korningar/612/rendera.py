# -*- coding: utf-8 -*-
'''Renderar fasadritning (2 blad) + planritning for ett fall.'''
import json
import math
import os
import sys
sys.path.insert(0, '/Users/max/StartKlart')
import pymupdf
from shapely.geometry import Polygon
from startklart.generators.fasad_geometri import (
    byggnad_matt, skorsten_lage)
from startklart.generators.fasadritning import rita_fasadritning
from startklart.generators.planritning_inomhus import (
    generate_planritning_inomhus)


def _rendera_fall(poly, pts, eldstad_world, genomforing_world, fallnamn,
                   utmapp):
    bl, bb, _ = byggnad_matt(poly)
    sxm, sym = skorsten_lage(poly, eldstad_world)
    gxm, gym = skorsten_lage(poly, genomforing_world)
    a_matt = round(math.hypot(gxm - sxm, gym - sym), 2)
    d = {
        'kommunnamn': 'T\u00e4by',
        'beteckning': 'T\u00e4by Lah\u00e4ll 12:9',
        'langd_m': bl, 'bredd_m': bb,
        'takform': 'sadeltak',
        'vagghojd_m': 2.75,
        'taklutning_grader': 27.0,
        'skorsten_x_m': sxm, 'skorsten_y_m': sym,
        'genomforing_x_m': gxm, 'genomforing_y_m': gym,
        'a_matt_m': a_matt,
        'rokkanal_typ': 'invandig',
        'polygon': pts,
        'skorsten_punkt': eldstad_world,
    }
    pdf, _png, meta = rita_fasadritning(d)
    pdf_path = os.path.join(utmapp, 'fasadritning_%s.pdf' % fallnamn)
    with open(pdf_path, 'wb') as f:
        f.write(pdf)
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    sidor = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=120)
        p = os.path.join(utmapp, 'fasad_%s_sida%d.png' % (fallnamn, i + 1))
        pix.save(p)
        sidor.append(p)
    doc.close()
    plan_poly = Polygon(pts)
    plan_path = os.path.join(utmapp, 'plan_%s.png' % fallnamn)
    pil_info = {}
    minx, miny, _, _ = plan_poly.bounds
    eld_lokal = (eldstad_world[0] - minx, eldstad_world[1] - miny)
    gen_lokal = (genomforing_world[0] - minx, genomforing_world[1] - miny)
    generate_planritning_inomhus(
        plan_poly, object_pos_m=eld_lokal,
        skorsten_pos_m=gen_lokal,
        object_type='eldstad', antal_vaningar=1,
        eldstad_vaning='bottenvaning',
        trakt='LAHALL', block='12', enhet='9',
        output_path=plan_path,
        beteckning='T\u00e4by Lah\u00e4ll 12:9',
        rumsnamn='Vardagsrum',
        _pil_info_out=pil_info,
        skorsten_bredd_m=0.42)
    return {
        'pdf': pdf_path,
        'fasad_sidor': sidor,
        'plan': plan_path,
        'meta': {
            'fasad_vaderstreck_langsida': meta.get('fasad_vaderstreck_langsida'),
            'fasad_vaderstreck_gavel': meta.get('fasad_vaderstreck_gavel'),
            'nockhojd_m': meta.get('nockhojd_m'),
            'skorsten_topp_m': meta.get('skorsten_topp_m'),
            'planskiss_norrpil_vinkel': pil_info.get('norrpil_vinkel_deg'),
        },
    }


def main():
    hd = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(hd, 'lahall_poly.json'), 'r',
              encoding='utf-8') as f:
        data = json.load(f)
    pts = data['huvudbyggnad']['coords_sweref']
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    poly = Polygon(pts)
    with open(os.path.join(hd, 'punkter.json'), 'r', encoding='utf-8') as f:
        p = json.load(f)
    so_world = tuple(p['so_world'])
    nv_world = tuple(p['nv_world'])
    utmapp = os.path.join(hd, 'bilder')
    os.makedirs(utmapp, exist_ok=True)
    print('== FALL A: eldstad SO, genomforing NV ==')
    a = _rendera_fall(poly, pts, so_world, nv_world, 'A_so_eld', utmapp)
    print(json.dumps(a, indent=2, ensure_ascii=False))
    print('== FALL B: eldstad NV, genomforing SO ==')
    b = _rendera_fall(poly, pts, nv_world, so_world, 'B_nv_eld', utmapp)
    print(json.dumps(b, indent=2, ensure_ascii=False))
    with open(os.path.join(hd, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({'A': a, 'B': b}, f, indent=2, ensure_ascii=False)


if __name__ == '__main__':
    sys.exit(main())
