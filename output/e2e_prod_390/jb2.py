#!/usr/bin/env python3
'''JB2: testa kontroll efter deploy mot produktion.
(a) varumarken innehaller Contura och Jotul men INTE Schiedel.
(b) Contura 510 Style har rokror_diameter_mm 150, i51 saknar varde.
(c) POST /api/generate/eldstad for 0160 LAHALL 12:9 med 510 Style rokror 150.
(d) samma med i51 rokror 150.
(e) 0188 MARUM 8:32 med i51 utan rokror -> 200.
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


def a_varumarken(s):
    r = s.get(BAS + '/api/produkter/eldstad/varumarken', timeout=30)
    r.raise_for_status()
    data = r.json()
    marken = list(data.get('varumarken', []))
    print('a varumarken count:', len(marken))
    print('a Contura in list:', 'Contura' in marken)
    print('a Jotul in list:', ('Jotul' in marken) or ('J\u00f8tul' in marken))
    print('a Schiedel in list:', 'Schiedel' in marken)
    return marken


def b_modeller(s):
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    r.raise_for_status()
    data = r.json()
    style_510 = None
    i51 = None
    for m in data.get('modeller', []):
        vn = (m.get('visningsnamn') or '').strip()
        if vn == '510 Style':
            style_510 = m
        if vn.lower() == 'i51':
            i51 = m
    print('b 510 Style:', style_510)
    print('b i51:', i51)
    return style_510, i51


def bas_form(prod_id, varumarke, modell):
    return {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'tillverkare': varumarke,
        'modell': modell,
        'produkt_id': prod_id,
        'rokkanal_typ': 'invandig',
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
    return r.status_code


def c_510_rokror(s, m):
    data = bas_form(m['produkt_id'], m['varumarke'], m['modell'])
    data['rokror_diameter_mm'] = '150'
    return kor_generera(s, data, 'c 510_rokror150')


def d_i51_rokror(s, m):
    data = bas_form(m['produkt_id'], m['varumarke'], m['modell'])
    data['rokror_diameter_mm'] = '150'
    return kor_generera(s, data, 'd i51_rokror150')


def e_marum_i51(s, m):
    data = bas_form(m['produkt_id'], m['varumarke'], m['modell'])
    data['kommun_kod'] = '0188'
    data['trakt'] = 'MARUM'
    data['block'] = '8'
    data['enhet'] = '32'
    return kor_generera(s, data, 'e 0188 MARUM i51 utan rokror')


def main():
    s = ny_session()
    a_varumarken(s)
    style_510, i51 = b_modeller(s)
    if not style_510 or not i51:
        raise SystemExit('b: 510 Style eller i51 saknas')
    c_510_rokror(s, style_510)
    d_i51_rokror(s, i51)
    e_marum_i51(s, i51)


if __name__ == '__main__':
    main()
