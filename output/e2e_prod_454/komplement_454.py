#!/usr/bin/env python3
'''Session 454 komplement: rendera PNG + rivningens kontrollplan.'''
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


def kod():
    with open(os.path.abspath(HEMLIGT), 'r', encoding='utf-8') as f:
        return f.read().strip()


def session():
    s = requests.Session()
    r = s.post(BAS + '/api/pilot/kod', json={'kod': kod()}, timeout=30)
    r.raise_for_status()
    return s


def las_pdf_bytes(path):
    with open(path, 'rb') as f:
        return f.read()


def rendera_png(pdf_path, png_path, dpi=120, sida=0):
    doc = pymupdf.open(pdf_path)
    p = doc[sida]
    w_mm = p.rect.width / 72.0 * 25.4
    h_mm = p.rect.height / 72.0 * 25.4
    pix = p.get_pixmap(dpi=dpi)
    pix.save(png_path)
    doc.close()
    print('renderad:', png_path, 'sida mm:', round(w_mm, 1), 'x',
          round(h_mm, 1))


def text_ur_pdf(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    text = ''
    for p in doc:
        text += p.get_text()
    doc.close()
    return text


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


def generera_rivning_kontrollplan(s):
    '''Testa /api/generate/kontrollplan_rivning med 0160 LAHALL 12:9.'''
    d = {
        'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9',
        'kommun_kod': '0160',
        'typ_av_byggnad': 'Garage',
        'area_kvm': '120',
        'ar_byggd': '1980',
        'material_tak': 'tegel',
        'material_stomme': 'tra',
        'material_fasad': 'tra',
        'inom_detaljplan': 'ja',
        'sarskilt_varde': 'nej',
        'far_uppforas_utan_bygglov': 'nej',
    }
    r = s.post(BAS + '/api/generate/kontrollplan_rivning',
                data=d, timeout=180)
    print('rivning kontrollplan status:', r.status_code)
    if r.status_code != 200:
        print('body first 500:', r.text[:500])
        return None
    rj = r.json()
    print('resp keys:', list(rj.keys()))
    fil = rj.get('file')
    if not fil:
        print('ingen file i svar')
        return None
    rr = s.get(BAS + '/files/' + fil, timeout=60)
    rr.raise_for_status()
    return rr.content


def main():
    s = session()
    # Rendera fasad (a) och kontrollplan (a)
    fasad_a = os.path.join(UT, 'a_invandig_fasadritning.pdf')
    kontr_a = os.path.join(UT, 'a_invandig_kontrollplan.pdf')
    if os.path.exists(fasad_a):
        rendera_png(fasad_a, os.path.join(UT, 'fasad_a.png'), dpi=120)
    else:
        print('FEL: saknar', fasad_a)
    if os.path.exists(kontr_a):
        rendera_png(kontr_a, os.path.join(UT, 'kontrollplan_a.png'), dpi=120)
    else:
        print('FEL: saknar', kontr_a)

    # Hitta och inspektera kundguide ur (a)-zipen
    for zp in sorted(os.listdir(UT)):
        if zp.endswith('.zip'):
            print('zip hittad:', zp)
    # Alternativt: generera om en (a) och spara kundguide
    # Vi laser direkt fran produktion
    print('\n--- Kundguide ur ny (a) ---')
    # Skapa en ny zip for att plocka ut kundguide.pdf
    data = {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9',
        'tillverkare': 'Contura', 'modell': '510 Style',
        'rokkanal_typ': 'invandig',
        'montor_firma': 'Testfirma AB', 'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567', 'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum',
        'placement_x': '9.81', 'placement_y': '6.84',
        'innervagg_finns': 'nej',
        'eld_riktning_grad': '270',
        'takform': 'sadeltak', 'vagghojd_m': '2.7',
        'taklutning_grader': '27',
        'rokkanal_fasad': '0', 'rokkanal_position': '0.5',
        'skorsten_over_nock_m': '1.0',
    }
    # Ta produkt_id
    pr = s.get(BAS + '/api/produkter/eldstad/modeller',
                params={'varumarke': 'Contura'}, timeout=30)
    for m in pr.json().get('modeller', []):
        if '510 Style' in (m.get('modell', '') or m.get('visningsnamn', '')):
            data['produkt_id'] = m.get('produkt_id') or m.get('id')
            break
    r = s.post(BAS + '/api/generate/eldstad', data=data, timeout=240)
    if r.status_code == 200:
        zip_rel = r.json().get('zip')
        zr = s.get(BAS + '/files/' + zip_rel, timeout=120)
        zr.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(zr.content)) as zf:
            for m in zf.namelist():
                if 'kundguide' in m.lower():
                    body = zf.read(m)
                    with open(os.path.join(UT, 'kundguide_a.pdf'), 'wb') as f:
                        f.write(body)
                    kt = text_ur_pdf(body)
                    print('kundguide innehaller "branschstandard":',
                          'branschstandard' in kt)
                    print('kundguide fonter:',
                          sorted(pdf_typsnitt(body))[:5])
                    break

    # Rivningens kontrollplan
    print('\n--- Rivningens kontrollplan ---')
    rivn = generera_rivning_kontrollplan(s)
    if rivn:
        pfad = os.path.join(UT, 'rivning_kontrollplan.pdf')
        with open(pfad, 'wb') as f:
            f.write(rivn)
        rtext = text_ur_pdf(rivn)
        fonter = pdf_typsnitt(rivn)
        print('rivn kontrollplan fonter:', sorted(fonter))
        print('rivn kontrollplan har Inter:',
              any('Inter' in f for f in fonter))
        print('rivn kontrollplan ingen "{\'":', "{'" not in rtext)
        rendera_png(pfad, os.path.join(UT, 'rivning_kontrollplan.png'),
                    dpi=120)


if __name__ == '__main__':
    main()
