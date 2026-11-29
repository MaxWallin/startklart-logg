#!/usr/bin/env python3
'''Tolka en extraherad zip: visa texten ur fasadritning, planritning
och kontrollplan sa att vi kan hitta LAHALL och kontrollpunkterna.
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
    s.post(BAS + '/api/pilot/kod', json={'kod': las_e2e_kod()}, timeout=30)
    return s


def bas_form(prod_id, varumarke, modell, rokkanal='invandig'):
    return {
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12',
        'enhet': '9', 'tillverkare': varumarke, 'modell': modell,
        'produkt_id': prod_id, 'rokkanal_typ': rokkanal,
        'montor_firma': 'Testfirma AB', 'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567', 'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum', 'placement_x': '5.0', 'placement_y': '4.0',
        'innervagg_finns': 'nej', 'eld_riktning_grad': '270',
        'takform': 'sadeltak', 'vagghojd_m': '2.7',
        'taklutning_grader': '27', 'rokkanal_fasad': '0',
        'rokkanal_position': '0.5',
    }


def main():
    s = ny_session()
    r = s.get(BAS + '/api/produkter/eldstad/modeller',
              params={'varumarke': 'Contura'}, timeout=30)
    m = next(x for x in r.json()['modeller']
             if (x.get('visningsnamn') or '').strip() == '510 Style')
    d = bas_form(m['produkt_id'], m['varumarke'], m['modell'])
    r = s.post(BAS + '/api/generate/eldstad', data=d, timeout=240)
    zip_rel = r.json()['zip']
    zip_bytes = s.get(BAS + '/files/' + zip_rel, timeout=120).content
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for namn in zf.namelist():
            if '.pdf' not in namn:
                continue
            pdf = zf.read(namn)
            doc = fitz.open(stream=pdf, filetype='pdf')
            text = ''
            for p in doc:
                text += p.get_text() + '\n--- SIDA ---\n'
            doc.close()
            print('====', namn, '====')
            print(text)
            print()


if __name__ == '__main__':
    main()
