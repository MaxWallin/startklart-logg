#!/usr/bin/env python3
'''KG punkt 3: generera eldstad med befintlig skorsten + overvaning Sovrum,
kontrollera att 2_Planritning.pdf innehaller rumsnamnet for overvaningen.
'''
import io
import os
import sys
import zipfile

import requests
import fitz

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


def bas_form(prod_id, varumarke, modell):
    return {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'tillverkare': varumarke,
        'modell': modell,
        'produkt_id': prod_id,
        'rokkanal_typ': 'befintlig',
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
    }


def main():
    s = ny_session()
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    r.raise_for_status()
    style_510 = None
    for m in r.json().get('modeller', []):
        if (m.get('visningsnamn') or '').strip() == '510 Style':
            style_510 = m
            break
    if not style_510:
        raise SystemExit('510 Style saknas')
    print('510 Style produkt_id:', style_510['produkt_id'])

    data = bas_form(style_510['produkt_id'], style_510['varumarke'],
                    style_510['modell'])
    data['antal_vaningar'] = '2'
    data['eldstad_vaning'] = 'bottenvaning'
    data['rum_overvaning'] = 'Sovrum'

    r = s.post(BAS + '/api/generate/eldstad', data=data, timeout=240)
    print('A LAHALL 510 Style befintlig +ov Sovrum status:', r.status_code)
    if r.status_code != 200:
        print('body:', r.text[:1000])
        sys.exit(1)
    zip_rel = r.json().get('zip')
    print('zip:', zip_rel)
    zr = s.get(BAS + '/files/' + zip_rel, timeout=120)
    zr.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(zr.content)) as zf:
        members = zf.namelist()
        print('zip members:', members)
        plan = [n for n in members if '2_Planritning.pdf' in n]
        if not plan:
            raise SystemExit('ingen 2_Planritning.pdf i zip')
        pdf_bytes = zf.read(plan[0])
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    text = ''
    for p in doc:
        text += p.get_text()
    doc.close()
    print('Planritning innehaller Sovrum:', 'Sovrum' in text)
    if 'Sovrum' not in text:
        raise SystemExit('Planritning saknar Sovrum')

    data2 = bas_form(style_510['produkt_id'], style_510['varumarke'],
                     style_510['modell'])
    data2['kommun_kod'] = '0188'
    data2['trakt'] = 'MARUM'
    data2['block'] = '8'
    data2['enhet'] = '32'
    r2 = s.post(BAS + '/api/generate/eldstad', data=data2, timeout=240)
    print('B MARUM 8:32 status:', r2.status_code)
    if r2.status_code != 200:
        print('body:', r2.text[:1000])
        sys.exit(1)


if __name__ == '__main__':
    main()
