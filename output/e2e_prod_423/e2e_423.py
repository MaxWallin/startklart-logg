#!/usr/bin/env python3
'''Session 423 e2e-kod: generera eldstadspaket for tre fastigheter,
inspektera innehall utan mejl.

(a) 0160 LAHALL 12:9 Contura 510 Style invandig -> 200 + zip-medlemmar.
(b) samma med befintlig -> 200.
(c) 0188 MARUM 8:32 befintlig -> 200.
(d) Ur (a)-zip: fasadritningen har 'Krav enligt NVI 3000' och 'Skala 1:100';
    husets langsida 12,4 m matt till 124 mm (+-1 %).
    Planritningen 12,4 m = 124 mm (+-1 %).
    Kontrollplanen har 'BFS 2024:7' och 7 kontrollpunkter.
    Fastighetsbeteckningen innehaller 'LAHALL'.
'''
import io
import os
import re
import sys
import zipfile

import fitz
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


def bas_form(prod_id, varumarke, modell, rokkanal='invandig'):
    d = {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'tillverkare': varumarke,
        'modell': modell,
        'produkt_id': prod_id,
        'rokkanal_typ': rokkanal,
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum',
        'placement_x': '5.0',
        'placement_y': '4.0',
        'innervagg_finns': 'nej',
        'eld_riktning_grad': '270',
        'takform': 'sadeltak',
        'vagghojd_m': '2.7',
        'taklutning_grader': '27',
        'rokkanal_fasad': '0',
        'rokkanal_position': '0.5',
    }
    return d


def hamta_510_style(s):
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    r.raise_for_status()
    for m in r.json().get('modeller', []):
        if (m.get('visningsnamn') or '').strip() == '510 Style':
            return m
    raise SystemExit('510 Style saknas')


def kor_generera(s, data, markor):
    r = s.post(BAS + '/api/generate/eldstad', data=data, timeout=240)
    print(markor, 'POST status:', r.status_code)
    if r.status_code != 200:
        print(markor, 'body (first 2000):', r.text[:2000])
        return None
    rj = r.json()
    zip_rel = rj.get('zip')
    print(markor, 'zip:', zip_rel)
    zr = s.get(BAS + '/files/' + zip_rel, timeout=120)
    zr.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(zr.content)) as zf:
        members = zf.namelist()
    print(markor, 'zip members:', members)
    return zr.content


def text_ur_pdf(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    text = ''
    for p in doc:
        text += p.get_text()
    doc.close()
    return text


def mat_plan_rects_mm(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    page = doc[0]
    rects = []
    for d_ in page.get_drawings():
        rect = d_.get('rect')
        if rect is None:
            continue
        w = (rect.x1 - rect.x0) / 72.0 * 25.4
        h = (rect.y1 - rect.y0) / 72.0 * 25.4
        rects.append((w, h))
    doc.close()
    rects.sort(key=lambda r: -r[0])
    return rects


def mat_langsida_mm(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    page = doc[0]
    horis = []
    for d_ in page.get_drawings():
        for item in d_.get('items', []):
            if item[0] != 'l':
                continue
            p0, p1 = item[1], item[2]
            if abs(p1.y - p0.y) > 0.5:
                continue
            xa_mm = p0.x / 72.0 * 25.4
            xb_mm = p1.x / 72.0 * 25.4
            lo, hi = sorted((xa_mm, xb_mm))
            horis.append(hi - lo)
    doc.close()
    bredder = sorted([b for b in horis if b > 30], reverse=True)
    return bredder[:6]


def las_zip_medlem(zip_bytes, namn_del):
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        medlemmar = zf.namelist()
        for m in medlemmar:
            if namn_del in m:
                return zf.read(m)
    return None


def inspektera_zip(zip_bytes):
    fasad = las_zip_medlem(zip_bytes, 'Fasad')
    if not fasad:
        raise SystemExit('ingen fasadritning i zip')
    fasadtext = text_ur_pdf(fasad)
    print('d fasad har Krav enligt NVI 3000:',
          'Krav enligt NVI 3000' in fasadtext)
    print('d fasad har Skala 1:100:', 'Skala 1:100' in fasadtext)
    print('d fasad har Lah\u00e4ll/LAH\u00c4LL:',
          'LAH\u00c4LL' in fasadtext or 'Lah\u00e4ll' in fasadtext
          or 'LAHALL' in fasadtext)

    plan = las_zip_medlem(zip_bytes, 'Planritning')
    if not plan:
        raise SystemExit('ingen planritning i zip')
    plantext = text_ur_pdf(plan)
    print('d plan har Lah\u00e4ll/LAH\u00c4LL:',
          'LAH\u00c4LL' in plantext or 'Lah\u00e4ll' in plantext
          or 'LAHALL' in plantext)

    kontr = las_zip_medlem(zip_bytes, 'Kontrollplan')
    if not kontr:
        raise SystemExit('ingen kontrollplan i zip')
    kontrtext = text_ur_pdf(kontr)
    print('d kontrollplan har BFS 2024:7:', 'BFS 2024:7' in kontrtext)
    facit = [
        'BFS 2024:7 4 kap 3 & 13 \u00a7',
        'BFS 2024:7 4 kap 8 & 9 \u00a7, 4 kap 19 & 20 \u00a7',
        'BFS 2024:7 4 kap 10 \u00a7',
        'BFS 2024:7 4 kap 14, 16, 17 & 18 \u00a7',
        'BFS 2024:7 4 kap 21 \u00a7',
        'BFS 2024:8 9 kap 3 \u00a7',
        'Besiktningsprotokoll',
    ]
    traffar = [r for r in facit if r in kontrtext]
    print('d kontrollplan antal av 7 facit-rader:', len(traffar))

    fasad_breddar = mat_langsida_mm(fasad)
    print('d fasad topp 6 horisontella (mm):', fasad_breddar)
    print('d fasad har langsida ~124 mm:',
          any(abs(b - 124.0) < 1.24 for b in fasad_breddar))
    plan_rects = mat_plan_rects_mm(plan)
    print('d plan rects (w x h mm, topp 6 bredast):', plan_rects[:6])
    print('d plan har bbox ~124 mm bred:',
          any(abs(w - 124.0) < 1.24 for w, h in plan_rects))


def main():
    s = ny_session()
    style_510 = hamta_510_style(s)
    print('510 Style produkt_id:', style_510['produkt_id'])

    a_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='invandig')
    a_zip = kor_generera(s, a_data, 'a 0160 LAHALL 510Style invandig')
    if not a_zip:
        raise SystemExit('a misslyckades')

    b_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='befintlig')
    b_zip = kor_generera(s, b_data, 'b 0160 LAHALL 510Style befintlig')
    if not b_zip:
        raise SystemExit('b misslyckades')

    c_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='befintlig')
    c_data['kommun_kod'] = '0188'
    c_data['trakt'] = 'MARUM'
    c_data['block'] = '8'
    c_data['enhet'] = '32'
    c_zip = kor_generera(s, c_data, 'c 0188 MARUM 510Style befintlig')
    if not c_zip:
        raise SystemExit('c misslyckades')

    inspektera_zip(a_zip)


if __name__ == '__main__':
    main()
