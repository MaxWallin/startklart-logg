#!/usr/bin/env python3
'''Session 428 e2e: befintlig skorstens hojd matas in, provas mot NVI 3000.

(a) 0160 LAHALL 12:9 Contura 510 Style invandig -> 200, kontrollplanen BFS 2024:7
    + 7 facit-rader (ingen hojdrad), fasadritning 'Krav enligt NVI 3000', langsida 124 mm.
(b) befintlig, befintlig_skorsten_hojd_over_tak_m=0,5 -> 200. Fasadritningen har
    'Befintlig skorsten: 0,5 m over tacktackningen (uppmatt)' + 'Uppfyller inte kravet
    i NVI 3000.', ingen 'A-punkt'. Kontrollplanen har hojdraden med Skorstensfejartekniker.
    Kundguiden har 'Sotaren kontrollerar vid besiktningen'.
(c) befintlig 1,5 -> 200, ingen 'Uppfyller inte'.
(d) befintlig utan varde -> 200 + 'hojden ej uppmatt'.
(e) befintlig 0,2 -> 400.
(f) 0188 MARUM 8:32 invandig -> 200.
'''
import io
import os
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
        return r.status_code, None
    rj = r.json()
    zip_rel = rj.get('zip')
    print(markor, 'zip:', zip_rel)
    zr = s.get(BAS + '/files/' + zip_rel, timeout=120)
    zr.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(zr.content)) as zf:
        members = zf.namelist()
    print(markor, 'zip members:', members)
    return r.status_code, zr.content


def text_ur_pdf(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    text = ''
    for p in doc:
        text += p.get_text()
    doc.close()
    return text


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
        for m in zf.namelist():
            if namn_del in m:
                return zf.read(m)
    return None


def inspektera_a(zip_bytes):
    print('--- (a) INSPEKTION ---')
    fasad = las_zip_medlem(zip_bytes, 'Fasad')
    if not fasad:
        raise SystemExit('ingen fasadritning i a-zip')
    ftext = text_ur_pdf(fasad)
    print('a fasad har Krav enligt NVI 3000:',
          'Krav enligt NVI 3000' in ftext)
    bredder = mat_langsida_mm(fasad)
    print('a fasad topp bredder (mm):', bredder)
    print('a fasad har langsida ~124 mm (+-1%):',
          any(abs(b - 124.0) < 1.24 for b in bredder))

    kontr = las_zip_medlem(zip_bytes, 'Kontrollplan')
    ktext = text_ur_pdf(kontr)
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
    print('a kontrollplan saknar hojdrad (ingen "h\u00f6jd \u00f6ver tak"):',
          'h\u00f6jd \u00f6ver tak' not in ktext)


def inspektera_b(zip_bytes):
    print('--- (b) INSPEKTION ---')
    fasad = las_zip_medlem(zip_bytes, 'Fasad')
    if not fasad:
        raise SystemExit('ingen fasadritning i b-zip')
    ftext = text_ur_pdf(fasad)
    print('b fasad har "Befintlig skorsten: 0,5 m \u00f6ver '
          'takt\u00e4ckningen (uppm\u00e4tt)":',
          'Befintlig skorsten: 0,5 m \u00f6ver takt\u00e4ckningen '
          '(uppm\u00e4tt)' in ftext)
    print('b fasad har "Uppfyller inte kravet i NVI 3000.":',
          'Uppfyller inte kravet i NVI 3000.' in ftext)
    print('b fasad saknar "A-punkt":', 'A-punkt' not in ftext)

    kontr = las_zip_medlem(zip_bytes, 'Kontrollplan')
    ktext = text_ur_pdf(kontr)
    print('b kontrollplan har hojdraden:',
          'Skorstenens h\u00f6jd \u00f6ver tak kontrollerad p\u00e5 plats '
          'mot NVI 3000' in ktext)
    print('b kontrollplan har "Skorstensfejartekniker":',
          'Skorstensfejartekniker' in ktext)

    guide = las_zip_medlem(zip_bytes, 'guide')
    if not guide:
        print('b VARN: ingen kundguide i zip')
    else:
        gtext = text_ur_pdf(guide)
        print('b kundguide har "Sotaren kontrollerar vid besiktningen":',
              'Sotaren kontrollerar vid besiktningen' in gtext)


def inspektera_c(zip_bytes):
    print('--- (c) INSPEKTION ---')
    fasad = las_zip_medlem(zip_bytes, 'Fasad')
    ftext = text_ur_pdf(fasad)
    print('c fasad saknar "Uppfyller inte":',
          'Uppfyller inte' not in ftext)
    print('c fasad har "Befintlig skorsten: 1,5 m":',
          'Befintlig skorsten: 1,5 m' in ftext)


def inspektera_d(zip_bytes):
    print('--- (d) INSPEKTION ---')
    fasad = las_zip_medlem(zip_bytes, 'Fasad')
    ftext = text_ur_pdf(fasad)
    print('d fasad har "h\u00f6jden ej uppm\u00e4tt":',
          'h\u00f6jden ej uppm\u00e4tt' in ftext)


def main():
    s = ny_session()
    style_510 = hamta_510_style(s)
    print('510 Style produkt_id:', style_510['produkt_id'])

    # (a) invandig
    a_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='invandig')
    a_code, a_zip = kor_generera(s, a_data, 'a invandig')
    if a_code != 200:
        raise SystemExit('a misslyckades')
    inspektera_a(a_zip)

    # (b) befintlig 0,5
    b_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='befintlig')
    b_data['befintlig_skorsten_hojd_over_tak_m'] = '0.5'
    b_code, b_zip = kor_generera(s, b_data, 'b befintlig 0,5')
    if b_code != 200:
        raise SystemExit('b misslyckades')
    inspektera_b(b_zip)

    # (c) befintlig 1,5
    c_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='befintlig')
    c_data['befintlig_skorsten_hojd_over_tak_m'] = '1.5'
    c_code, c_zip = kor_generera(s, c_data, 'c befintlig 1,5')
    if c_code != 200:
        raise SystemExit('c misslyckades')
    inspektera_c(c_zip)

    # (d) befintlig utan hojd
    d_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='befintlig')
    d_code, d_zip = kor_generera(s, d_data, 'd befintlig utan hojd')
    if d_code != 200:
        raise SystemExit('d misslyckades')
    inspektera_d(d_zip)

    # (e) befintlig 0,2 -> 400
    e_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='befintlig')
    e_data['befintlig_skorsten_hojd_over_tak_m'] = '0.2'
    e_code, _e = kor_generera(s, e_data, 'e befintlig 0,2')
    print('e vantar 400, fick:', e_code)
    if e_code != 400:
        raise SystemExit('e borde ge 400')

    # (f) 0188 MARUM 8:32 invandig
    f_data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                      style_510['modell'], rokkanal='invandig')
    f_data['kommun_kod'] = '0188'
    f_data['trakt'] = 'MARUM'
    f_data['block'] = '8'
    f_data['enhet'] = '32'
    f_code, f_zip = kor_generera(s, f_data, 'f 0188 MARUM invandig')
    if f_code != 200:
        raise SystemExit('f misslyckades')


if __name__ == '__main__':
    main()
