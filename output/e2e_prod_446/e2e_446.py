#!/usr/bin/env python3
'''Session 446 e2e: deploy 429-445 i produktion.

(a) 0160 LAHALL 12:9 Contura 510 Style invandig -> 200, kontrollplan BFS 2024:7
    + 7 facit-rader, fasadritning 'Krav enligt NVI 3000', langsida 124 mm.
(b) befintlig 0,5 -> 200 med 'Uppfyller inte kravet i NVI 3000.'.
(c) Eldstadens motivering via /api/actions/resolve: 'plan- och byggforordningen
    6 kap. 1 ' och inte 'PBL 6 kap 5'.
(d) Rivning via /api/actions/resolve:
    - utanfor 40 kvm -> varken lov eller anmalan
    - utanfor 60 kvm -> anmalan + 'plan- och byggforordningen 6 kap. 1 '
    - inom detaljplan -> bygglov + 'PBL 9 kap. 43 '
    - inom detaljplan + far_uppforas_utan_bygglov=True -> inget lov ('9 kap. 45 ')
    - svaren utan 'allman vag', '4,5 meter', '4 veckor'.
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
        print(markor, 'body (first 500):', r.text[:500])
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
    print('a fasad topp bredder (mm):', [round(b, 2) for b in bredder])
    print('a fasad har langsida ~124 mm (+-1%):',
          any(abs(b - 124.0) < 1.24 for b in bredder))
    print('a fasad saknar "A-punkt":', 'A-punkt' not in ftext)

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


def inspektera_b(zip_bytes):
    print('--- (b) INSPEKTION ---')
    fasad = las_zip_medlem(zip_bytes, 'Fasad')
    if not fasad:
        raise SystemExit('ingen fasadritning i b-zip')
    ftext = text_ur_pdf(fasad)
    print('b fasad har "Uppfyller inte kravet i NVI 3000.":',
          'Uppfyller inte kravet i NVI 3000.' in ftext)


def test_c_eldstad_lagrum(s):
    print('--- (c) ELDSTAD LAGRUM ---')
    for rokkanal in ('invandig', 'befintlig'):
        r = s.post(BAS + '/api/actions/resolve',
                   json={'action_id': 'eldstad', 'rokkanal_typ': rokkanal},
                   timeout=30)
        print(f'c eldstad {rokkanal} status:', r.status_code)
        rj = r.json()
        reason = rj.get('reason', '')
        legal = rj.get('legal_type', '')
        print(f'c eldstad {rokkanal} legal_type:', legal)
        print(f'c eldstad {rokkanal} har "plan- och byggforordningen":',
              'plan- och byggf\u00f6rordningen' in reason)
        print(f'c eldstad {rokkanal} har "6 kap. 1":', '6 kap. 1 \u00a7' in reason)
        print(f'c eldstad {rokkanal} saknar "PBL 6 kap 5":',
              'PBL 6 kap 5' not in reason)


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
        print(f'd rivning {namn} status:', r.status_code)
        rj = r.json()
        legal = rj.get('legal_type', '')
        reason = rj.get('reason', '')
        print(f'd rivning {namn} legal_type:', legal)
        print(f'd rivning {namn} reason:', reason[:200])
        if namn == 'utanfor 40 kvm':
            print(f'd rivning {namn} varken lov eller anmalan:',
                  legal == 'lovfri')
        if namn == 'utanfor 60 kvm':
            print(f'd rivning {namn} anmalan + PBF 6 kap 1:',
                  legal == 'anmalan' and 'plan- och byggf\u00f6rordningen' in reason
                  and '6 kap. 1 \u00a7' in reason)
        if namn == 'inom detaljplan 120 kvm':
            print(f'd rivning {namn} bygglov + PBL 9 kap 43:',
                  legal == 'bygglov' and 'PBL 9 kap. 43 \u00a7' in reason)
        if namn == 'inom + far_uppforas_utan_bygglov':
            print(f'd rivning {namn} inget lov + 9 kap 45:',
                  legal != 'bygglov' and '9 kap. 45 \u00a7' in reason)
        # Alla ska sakna de forbjudna strangarna
        print(f'd rivning {namn} saknar "allman vag":',
              'allm\u00e4n v\u00e4g' not in reason)
        print(f'd rivning {namn} saknar "4,5 meter":',
              '4,5 meter' not in reason)
        print(f'd rivning {namn} saknar "4 veckor":',
              '4 veckor' not in reason)


def main():
    s = ny_session()
    prod = hamta_510_style(s)
    prod_id = prod.get('id') or prod.get('produkt_id')

    # (a) invandig
    data_a = bas_form(prod_id, 'Contura', '510 Style', 'invandig')
    sc_a, zip_a = kor_generera(s, data_a, '(a)')
    if sc_a == 200 and zip_a:
        inspektera_a(zip_a)

    # (b) befintlig 0,5
    data_b = bas_form(prod_id, 'Contura', '510 Style', 'befintlig')
    data_b['befintlig_skorsten_hojd_over_tak_m'] = '0.5'
    sc_b, zip_b = kor_generera(s, data_b, '(b)')
    if sc_b == 200 and zip_b:
        inspektera_b(zip_b)

    # (c) eldstad lagrum
    test_c_eldstad_lagrum(s)
    # (d) rivning lagrum
    test_d_rivning_lagrum(s)


if __name__ == '__main__':
    main()
