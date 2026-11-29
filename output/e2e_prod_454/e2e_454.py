#!/usr/bin/env python3
'''Session 454 e2e mot produktion: deploy 444-455.

(a) 0160 LAH\u00c4LL 12:9 invandig, eldstad pa ostra langsidan -> 200
    fasadritningen: 'Fasad mot \u00f6ster' och 'Krav enligt NVI 3000'
    kontrollplanen: Inter, staende, 7 rader, BFS 2024:7, ingen "{'", ingen
    'docs/regler/', ingen '.,', ingen text utanfor sin tabellcell
    kundguiden: 'branschstandard'
(b) samma med utanpaliggande -> 'Fasad mot \u00f6ster'
(c) befintlig 0,5 -> 'branschstandard' i svaret
(d) rivning som 446 RE 3(d) med PBL 9 kap. 43/45; rivningens kontrollplan
    Inter, ingen "{'".
'''
import io
import json
import os
import sys
import zipfile

import pymupdf
import requests


BAS = 'https://startklart.ai'
UT = os.path.dirname(os.path.abspath(__file__))
HEMLIGT = os.path.join(os.path.dirname(UT), '..', 'lokal_hemligt',
                       'pilotkod_e2e.txt')


def las_kod():
    with open(os.path.abspath(HEMLIGT), 'r', encoding='utf-8') as f:
        return f.read().strip()


def ny_session():
    s = requests.Session()
    k = las_kod()
    r = s.post(BAS + '/api/pilot/kod', json={'kod': k}, timeout=30)
    if r.status_code != 200:
        raise SystemExit('pilot/kod gav %s' % r.status_code)
    return s


def hamta_fastighet(s, trakt, block, enhet, kommun_kod):
    r = s.post(BAS + '/fastighet/search',
                json={'trakt': trakt, 'block': block, 'enhet': enhet,
                      'kommun_kod': kommun_kod},
                timeout=120)
    r.raise_for_status()
    return r.json()


def hamta_510_style(s):
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    r.raise_for_status()
    for m in r.json().get('modeller', []):
        if '510 Style' in (m.get('modell', '') or m.get('visningsnamn', '')):
            return m
    return None


def bygg_data(prod_id, varumarke, modell, rokkanal, px, py,
               befintlig_hojd=None):
    d = {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12', 'enhet': '9',
        'tillverkare': varumarke, 'modell': modell,
        'produkt_id': prod_id,
        'rokkanal_typ': rokkanal,
        'montor_firma': 'Testfirma AB', 'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567', 'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum',
        'placement_x': str(px),
        'placement_y': str(py),
        'innervagg_finns': 'nej',
        'eld_riktning_grad': '270',
        'takform': 'sadeltak', 'vagghojd_m': '2.7',
        'taklutning_grader': '27',
        'rokkanal_fasad': '0',
        'rokkanal_position': '0.5',
        'skorsten_over_nock_m': '1.0',
    }
    if befintlig_hojd is not None:
        d['befintlig_skorsten_hojd_over_tak_m'] = str(befintlig_hojd)
    return d


def hamta_ostra_placering(s):
    fast = hamta_fastighet(s, 'LAH\u00c4LL', '12', '9', '0160')
    byggnader = [b for b in (fast.get('byggnader') or [])
                 if b.get('on_property')]
    byggnad = byggnader[0]
    coords = byggnad.get('coords_sweref') or []
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    bw = max(xs) - min(xs)
    bh = max(ys) - min(ys)
    px = bw - 0.8
    py = bh / 2.0
    return bw, bh, px, py


def kor_eldstad(s, data, markor):
    r = s.post(BAS + '/api/generate/eldstad', data=data, timeout=240)
    print(markor, 'POST status:', r.status_code)
    if r.status_code != 200:
        print(markor, 'body first 500:', r.text[:500])
        return r.status_code, None, None
    rj = r.json()
    print(markor, 'resp keys:', list(rj.keys()))
    zip_rel = rj.get('zip')
    print(markor, 'zip:', zip_rel)
    zr = s.get(BAS + '/files/' + zip_rel, timeout=120)
    zr.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(zr.content)) as zf:
        members = zf.namelist()
    print(markor, 'zip members:', members)
    return r.status_code, zr.content, rj


def las_zip_medlem(zip_bytes, namn_del):
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for m in zf.namelist():
            if namn_del in m:
                return zf.read(m), m
    return None, None


def text_ur_pdf(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    text = ''
    for p in doc:
        text += p.get_text()
    doc.close()
    return text


def pdf_sida_mm(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    p = doc[0]
    w_mm = p.rect.width / 72.0 * 25.4
    h_mm = p.rect.height / 72.0 * 25.4
    doc.close()
    return w_mm, h_mm


def pdf_typsnitt(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    fonter = set()
    for p in doc:
        for b in p.get_text('dict')['blocks']:
            for line in b.get('lines', []):
                for span in line.get('spans', []):
                    fonter.add(span.get('font', ''))
    doc.close()
    return fonter


def inspektera_a(zip_bytes, prefix):
    print('--- (a) INSPEKTION ---')
    fasad, fn = las_zip_medlem(zip_bytes, 'Fasad')
    if not fasad:
        print('a: ingen fasadritning i zip')
        return
    ftext = text_ur_pdf(fasad)
    print('a fasad "Fasad mot \u00f6ster":',
          'Fasad mot \u00f6ster' in ftext)
    print('a fasad "Krav enligt NVI 3000":',
          'Krav enligt NVI 3000' in ftext)
    with open(os.path.join(UT, prefix + '_fasadritning.pdf'), 'wb') as f:
        f.write(fasad)

    kontr, kn = las_zip_medlem(zip_bytes, 'Kontrollplan')
    if not kontr:
        print('a: ingen kontrollplan i zip')
        return
    ktext = text_ur_pdf(kontr)
    w_mm, h_mm = pdf_sida_mm(kontr)
    print('a kontrollplan sida mm: %.1f x %.1f' % (w_mm, h_mm))
    print('a kontrollplan staende (h>w):', h_mm > w_mm)
    fonter = pdf_typsnitt(kontr)
    print('a kontrollplan fonter:', sorted(fonter))
    print('a kontrollplan har Inter:',
          any('Inter' in f for f in fonter))
    print('a kontrollplan har BFS 2024:7:', 'BFS 2024:7' in ktext)
    facit = [
        'BFS 2024:7 4 kap 3 & 13 \u00a7',
        'BFS 2024:7 4 kap 8 & 9 \u00a7, 4 kap 19 & 20 \u00a7',
        'BFS 2024:7 4 kap 10 \u00a7',
        'BFS 2024:7 4 kap 14, 16, 17 & 18 \u00a7',
        'BFS 2024:7 4 kap 21 \u00a7',
        'BFS 2024:8 9 kap 3 \u00a7',
        'Besiktningsprotokoll',
    ]
    traffar = [r for r in facit if r in ktext]
    print('a kontrollplan antal av 7 facit-rader:', len(traffar))
    print('a kontrollplan ingen "{\'":', "{'" not in ktext)
    print('a kontrollplan ingen "docs/regler/":',
          'docs/regler/' not in ktext)
    print('a kontrollplan ingen ".,":', '.,' not in ktext)
    with open(os.path.join(UT, prefix + '_kontrollplan.pdf'), 'wb') as f:
        f.write(kontr)

    # Kolumn-test (test_kolumnbredd_455-logiken): vi laser bredder via lokal
    # import i senare steg.
    try:
        sys.path.insert(0, os.path.abspath(os.path.join(UT, '..', '..')))
        from startklart.generators.kontrollplan_eldstad import (
            _BREDDER as _E_BREDDER)
        from startklart.generators import kontrollplan_layout as _L
        granser = [_L.MARGIN_X]
        x = _L.MARGIN_X
        for b in _E_BREDDER:
            x += b
            granser.append(x)
        doc = pymupdf.open(stream=kontr, filetype='pdf')
        p = doc[0]
        # hitta tabellens y-granser via inre kolumnlinjer
        drawings = p.get_drawings()
        inner_x = []
        xx = _L.MARGIN_X
        for b in _E_BREDDER[:-1]:
            xx += b
            inner_x.append(xx)
        inner_x = inner_x[1:]
        y_min = y_max = None
        for dr in drawings:
            for it in dr.get('items', []):
                if it[0] == 'l':
                    p0, p1 = it[1], it[2]
                    if abs(p1.x - p0.x) < 0.5 and abs(p1.y - p0.y) > 2.0:
                        if not any(abs(p0.x - ix) < 0.5 for ix in inner_x):
                            continue
                        y0 = min(p0.y, p1.y)
                        y1 = max(p0.y, p1.y)
                        if y_min is None or y0 < y_min:
                            y_min = y0
                        if y_max is None or y1 > y_max:
                            y_max = y1
        spans = []
        for block in p.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line.get('spans', []):
                    t = span.get('text', '')
                    if t.strip():
                        spans.append((t, span['bbox']))
        overflod = []
        for t, bbox in spans:
            mid_y = (bbox[1] + bbox[3]) / 2.0
            if y_min is None or not (y_min - 1.0 <= mid_y <= y_max + 1.0):
                continue
            x0, _, x1, _ = bbox
            ok = False
            for i in range(len(granser) - 1):
                if x0 >= granser[i] - 0.5 and x1 <= granser[i + 1] + 0.5:
                    ok = True
                    break
            if not ok:
                overflod.append((t, bbox))
        print('a kontrollplan celler som rinner over kolumn:',
              len(overflod))
        for ov in overflod[:5]:
            print('  ', ov)
        doc.close()
    except Exception as e:
        print('a kolumn-test FEL:', e)

    # Kundguiden: innehaller 'branschstandard'
    guide, gn = las_zip_medlem(zip_bytes, 'Kundguide')
    if guide:
        gtext = text_ur_pdf(guide)
        print('a kundguide innehaller "branschstandard":',
              'branschstandard' in gtext)
    else:
        print('a: ingen Kundguide i zip')


def inspektera_b(zip_bytes, prefix):
    print('--- (b) INSPEKTION ---')
    fasad, fn = las_zip_medlem(zip_bytes, 'Fasad')
    if not fasad:
        print('b: ingen fasadritning')
        return
    ftext = text_ur_pdf(fasad)
    print('b fasad "Fasad mot \u00f6ster":',
          'Fasad mot \u00f6ster' in ftext)
    with open(os.path.join(UT, prefix + '_fasadritning.pdf'), 'wb') as f:
        f.write(fasad)


def inspektera_c(resp_json):
    print('--- (c) INSPEKTION ---')
    body = json.dumps(resp_json, ensure_ascii=False)
    print('c svar innehaller "branschstandard":',
          'branschstandard' in body)


def test_d_rivning_lagrum(s):
    print('--- (d) RIVNING LAGRUM ---')
    fall = [
        ('utanfor 40 kvm', {'action_id': 'rivning', 'inom_detaljplan': False,
                            'area': 40.0}),
        ('utanfor 60 kvm', {'action_id': 'rivning', 'inom_detaljplan': False,
                            'area': 60.0}),
        ('inom detaljplan 120 kvm', {'action_id': 'rivning',
                                      'inom_detaljplan': True, 'area': 120.0}),
        ('inom + far_uppforas_utan_bygglov',
         {'action_id': 'rivning', 'inom_detaljplan': True, 'area': 25.0,
          'far_uppforas_utan_bygglov': True}),
    ]
    for namn, payload in fall:
        r = s.post(BAS + '/api/actions/resolve', json=payload, timeout=30)
        rj = r.json()
        legal = rj.get('legal_type', '')
        reason = rj.get('reason', '')
        print(f'd rivning {namn} status:', r.status_code, 'legal_type:', legal)
        print(f'd rivning {namn} reason (first 220):', reason[:220])
        print(f'd rivning {namn} saknar "PBL PBL":', 'PBL PBL' not in reason)
        if namn == 'utanfor 40 kvm':
            print(f'd rivning {namn} varken lov eller anmalan:',
                  legal == 'lovfri')
        if namn == 'utanfor 60 kvm':
            print(f'd rivning {namn} anmalan + PBF 6 kap 1:',
                  legal == 'anmalan' and 'plan- och byggf\u00f6rordningen'
                  in reason and '6 kap. 1 \u00a7' in reason)
        if namn == 'inom detaljplan 120 kvm':
            print(f'd rivning {namn} bygglov + PBL 9 kap 43:',
                  legal == 'bygglov' and 'PBL 9 kap. 43 \u00a7' in reason)
        if namn == 'inom + far_uppforas_utan_bygglov':
            print(f'd rivning {namn} inget lov + 9 kap 45:',
                  legal != 'bygglov' and '9 kap. 45 \u00a7' in reason)


def main():
    s = ny_session()
    bw, bh, px, py = hamta_ostra_placering(s)
    print('bbox w=%.1f h=%.1f, placering (ostlig) x=%.2f y=%.2f'
          % (bw, bh, px, py))

    prod = hamta_510_style(s)
    if not prod:
        raise SystemExit('Contura 510 Style saknas')
    prod_id = prod.get('produkt_id') or prod.get('id')
    varumarke = prod.get('varumarke') or 'Contura'
    modell = prod.get('modell') or '510 Style'

    # (a) invandig
    data_a = bygg_data(prod_id, varumarke, modell, 'invandig', px, py)
    sc_a, zip_a, rj_a = kor_eldstad(s, data_a, '(a)')
    if sc_a == 200 and zip_a:
        inspektera_a(zip_a, 'a_invandig')

    # (b) utanpaliggande
    data_b = bygg_data(prod_id, varumarke, modell, 'utanpaliggande', px, py)
    sc_b, zip_b, rj_b = kor_eldstad(s, data_b, '(b)')
    if sc_b == 200 and zip_b:
        inspektera_b(zip_b, 'b_utanpa')

    # (c) befintlig 0,5
    data_c = bygg_data(prod_id, varumarke, modell, 'befintlig', px, py,
                        befintlig_hojd=0.5)
    sc_c, zip_c, rj_c = kor_eldstad(s, data_c, '(c)')
    if sc_c == 200 and rj_c:
        inspektera_c(rj_c)

    # (d) rivning lagrum
    test_d_rivning_lagrum(s)


if __name__ == '__main__':
    main()
