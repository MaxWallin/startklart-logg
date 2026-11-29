#!/usr/bin/env python3
'''GU 2: POST /api/generate/eldstad for 0160 LAHALL 12:9 scenarios + 0188.
Anvander requests, satter sk_pilot-cookie via /api/pilot/kod.
Hamtar zip, extraherar planritning, verifierar via PyMuPDF, renderar PNG.
'''
import io
import json
import os
import re
import sys
import zipfile

import requests


BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))
HEMLIGT = os.path.join(os.path.dirname(UT), '..', 'lokal_hemligt',
                        'pilotkod_e2e.txt')


def las_e2e_kod():
    with open(os.path.abspath(HEMLIGT), 'r', encoding='utf-8') as f:
        return f.read().strip()


def ny_session():
    s = requests.Session()
    kod = las_e2e_kod()
    r = s.post(BAS + '/api/pilot/kod', json={'kod': kod}, timeout=30)
    if r.status_code != 200:
        raise SystemExit('pilot/kod gav %s' % r.status_code)
    return s


def hamta_contura_i8_produkt_id(s):
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    r.raise_for_status()
    data = r.json()
    for m in data.get('modeller', []):
        if m.get('visningsnamn', '').strip().lower() == 'i8':
            return m['produkt_id'], m['varumarke'], m['modell']
    raise SystemExit('Contura i8 ej hittad')


def _bas_form(prod_id, varumarke, modell):
    return {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'tillverkare': varumarke,
        'modell': modell,
        'produkt_id': prod_id,
        'rokkanal_typ': 'invandig',
        'rokror_diameter_mm': '150',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum',
    }


def post_generera(s, data):
    r = s.post(BAS + '/api/generate/eldstad', data=data, timeout=240)
    return r


def hamta_zip(s, zip_rel):
    r = s.get(BAS + '/files/' + zip_rel, timeout=120)
    r.raise_for_status()
    return r.content


def las_plan_bytes(zip_bytes):
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for n in zf.namelist():
            if '2_Planritning' in n or 'planritning' in n.lower():
                with zf.open(n) as src:
                    return src.read()
    return None


def las_sit_bytes(zip_bytes):
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for n in zf.namelist():
            if '1_Situationsplan' in n:
                with zf.open(n) as src:
                    return src.read()
    return None


def kontroll_sit(pdf_bytes, scenario):
    import pymupdf
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    page = doc[0]
    drawings = page.get_drawings()
    roda_trianglar = 0
    fastighetsgrans = 0
    for d in drawings:
        fill = d.get('fill')
        items = d.get('items', [])
        bbox = d.get('rect')
        is_red = False
        if fill is not None:
            r, g, b = fill if len(fill) == 3 else (fill[0], fill[1], fill[2])
            if r > 0.6 and g < 0.4 and b < 0.4:
                is_red = True
        pts = 0
        for it in items:
            if it[0] == 'l':
                pts += 1
            elif it[0] == 'c':
                pts += 3
        if is_red and pts <= 4 and bbox is not None:
            w = bbox.width
            h = bbox.height
            if w < 20 and h < 20:
                roda_trianglar += 1
        for it in items:
            if it[0] == 'l':
                fastighetsgrans += 1
    all_text = page.get_text()
    print('sit', scenario, 'drawings:', len(drawings),
          'roda_trianglar:', roda_trianglar,
          'linjer:', fastighetsgrans)
    print('sit', scenario, 'text kort:', all_text[:300])
    return doc


def kontroll_plan(pdf_bytes, scenario):
    import pymupdf
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    spans = []
    all_texts = []
    for page in doc:
        d = page.get_text('dict')
        for block in d.get('blocks', []):
            for line in block.get('lines', []):
                for span in line.get('spans', []):
                    t = (span.get('text') or '').strip()
                    if t:
                        spans.append((t, span['bbox']))
                        all_texts.append(t)
    print('scenario', scenario, 'spans count:', len(spans))
    print('scenario', scenario, 'all text:', all_texts)
    ett_m = [b for t, b in spans if t == '< 1 m']
    noll_m = [b for t, b in spans if t == '0,0 m']
    rad_fv = [t for t in all_texts
              if 'Innerv\u00e4gg inom 1 m fr\u00e5n eldstaden' in t]
    rumsnamn = [b for t, b in spans if t.isupper() and len(t) >= 3
                and ' m' not in t and t not in ('A', '< 1 m')
                and 'INNERV' not in t]
    a_rects = [b for t, b in spans if t == 'A']
    pil_rects = [b for t, b in spans if '< 1 m' in t or '0,0 m' in t
                 or (re.match(r'^\d+,\d m$', t) and ' m' in t)]
    print('scenario', scenario, '< 1 m etiketter:', len(ett_m))
    print('scenario', scenario, '0,0 m etiketter:', len(noll_m))
    print('scenario', scenario, 'raden "Innervagg inom 1 m":', len(rad_fv),
          'first:', rad_fv[0] if rad_fv else None)
    print('scenario', scenario, 'rumsnamn-kandidater:', rumsnamn)
    print('scenario', scenario, 'A-rects:', a_rects)
    # Overlap check (A, rumsnamn, pil-etiketter, raden)
    rad_rects = [b for t, b in spans if 'Innerv\u00e4gg inom 1 m' in t
                 or 'Legend' in t]
    all_check = rad_rects + a_rects + rumsnamn + pil_rects
    overlapps = []
    for i in range(len(all_check)):
        for j in range(i + 1, len(all_check)):
            a = all_check[i]
            b = all_check[j]
            ol = (a[0] < b[2] and b[0] < a[2]
                  and a[1] < b[3] and b[1] < a[3])
            if ol:
                overlapps.append((a, b))
    print('scenario', scenario, 'overlapps:', len(overlapps))
    return doc, spans


def rendera(pdf_bytes, out_path):
    import pymupdf
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    pix = doc[0].get_pixmap(dpi=180)
    pix.save(out_path)


def kor_scenario(s, prod_id, varumarke, modell, scenario):
    data = _bas_form(prod_id, varumarke, modell)
    if scenario == 'fv':
        # eldstaden mitt i rummet med innervagg_finns=ja + framfor,vanster
        data['placement_x'] = '5.0'
        data['placement_y'] = '4.0'
        data['innervagg_finns'] = 'ja'
        data['innervagg_sidor'] = 'framfor,vanster'
        data['innervagg_brannbar'] = 'ja'
        data['eld_riktning_grad'] = '270'
    elif scenario == 'horn':
        data['placement_x'] = '1.5'
        data['placement_y'] = '1.5'
        data['innervagg_finns'] = 'nej'
        data['eld_riktning_grad'] = '45'
    r = post_generera(s, data)
    print('scenario', scenario, 'POST status', r.status_code)
    if r.status_code != 200:
        print('body first 2000:', r.text[:2000])
        return
    rj = r.json() if r.headers.get('content-type', '').startswith('application/json') else None
    run_id = rj.get('run_id') if rj else None
    zip_rel = rj.get('zip') if rj else None
    print('scenario', scenario, 'run_id', run_id, 'zip', zip_rel)
    zb = hamta_zip(s, zip_rel)
    plan = las_plan_bytes(zb)
    if not plan:
        print('scenario', scenario, 'INGEN PLAN i zip')
        return
    kontroll_plan(plan, scenario)
    rendera(plan, os.path.join(UT, 'plan_' + scenario + '.png'))
    if scenario == 'fv':
        sit = las_sit_bytes(zb)
        if sit:
            kontroll_sit(sit, scenario)
            rendera(sit, os.path.join(UT, 'situationsplan.png'))


def kor_marum(s):
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    r.raise_for_status()
    m = r.json()['modeller'][0]
    data = {
        'kommun_kod': '0188',
        'trakt': 'MARUM',
        'block': '8',
        'enhet': '32',
        'tillverkare': m['varumarke'],
        'modell': m['modell'],
        'produkt_id': m['produkt_id'],
        'placement_x': '5.0',
        'placement_y': '4.0',
        'rokkanal_typ': 'invandig',
        'innervagg_finns': 'nej',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
    }
    r = post_generera(s, data)
    print('0188 MARUM 8:32 POST status', r.status_code)
    if r.status_code != 200:
        print('body first 2000:', r.text[:2000])


def main():
    s = ny_session()
    prod_id, varumarke, modell = hamta_contura_i8_produkt_id(s)
    print('Contura i8:', prod_id, varumarke, modell)
    kor_scenario(s, prod_id, varumarke, modell, 'fv')
    kor_scenario(s, prod_id, varumarke, modell, 'horn')
    kor_marum(s)


if __name__ == '__main__':
    main()
