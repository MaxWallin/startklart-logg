#!/usr/bin/env python3
'''Session 448 RP-utredning: LAHALL 12:9 (0160) och MARUM 8:32 (0188).

Mal: fastsalla att skorstenen ritas pa fel sida i planskiss/fasad for
LAHALL 12:9 nar eldstaden placeras pa ostra langsidan, och att B-pilen
korsar en vagglinje. Prova aven kontrollfastighet MARUM 8:32.

Kor mot lokal server 127.0.0.1:8000. Inga mockade polygoner - LM-data
hamtas via /api/fastighet. Spara zip-uttag + plan/fasad-pdfs.
'''
import io
import json
import math
import os
import sys
import zipfile

import fitz
import requests


BAS = 'http://127.0.0.1:8000'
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
        if '510 Style' in m.get('modell', ''):
            return m
    return None


def valj_ostlig(byggnad):
    '''Returnerar (placement_x, placement_y) som offset fran byggnadens
    SW-hornpunkt i meter (placement_x=0 ar vastligaste).
    '''
    coords = byggnad.get('coords_sweref') or []
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    minx = min(xs)
    maxx = max(xs)
    miny = min(ys)
    maxy = max(ys)
    bw = maxx - minx
    bh = maxy - miny
    # Ostlig placering: hog x = oster. Lamna 0.8 m marginal till ostra vagg.
    return bw - 0.8, bh / 2.0, bw, bh


def kor_eldstad(s, kommun, trakt, block, enhet, prod, rokkanal, placering,
                 polygon, byggnad):
    coords = polygon.get('coords_sweref') or byggnad.get('coords_sweref')
    d = {
        'kommun_kod': kommun,
        'trakt': trakt,
        'block': block,
        'enhet': enhet,
        'tillverkare': prod['varumarke'],
        'modell': prod['modell'],
        'produkt_id': prod['produkt_id'],
        'rokkanal_typ': rokkanal,
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum',
        'placement_x': str(placering[0]),
        'placement_y': str(placering[1]),
        'innervagg_finns': 'nej',
        'eld_riktning_grad': '270',
        'takform': 'sadeltak',
        'vagghojd_m': '2.7',
        'taklutning_grader': '27',
        'rokkanal_fasad': '0',
        'rokkanal_position': '0.5',
    }
    r = s.post(BAS + '/api/generate/eldstad', data=d, timeout=600)
    return r


def spara_pdfs(resp, prefix):
    if resp.status_code != 200:
        print('FEL %s status=%s detail=%s' % (prefix, resp.status_code,
                                                resp.text[:500]))
        return None, None
    body = resp.json()
    zip_rel = body.get('zip')
    output_root = os.path.abspath(
        os.path.join(UT, '..', '..', 'startklart', 'output'))
    zp = os.path.join(output_root, zip_rel)
    print(' zip=%s run_id=%s' % (zp, body.get('run_id')))
    z = zipfile.ZipFile(zp)
    namn = z.namelist()
    plan = fasad = None
    for n in namn:
        if 'Planritning' in n:
            plan = os.path.join(UT, prefix + '_planritning.pdf')
            with open(plan, 'wb') as f:
                f.write(z.read(n))
        elif 'Fasad' in n or 'fasad' in n:
            fasad = os.path.join(UT, prefix + '_fasadritning.pdf')
            with open(fasad, 'wb') as f:
                f.write(z.read(n))
    return plan, fasad


def mat_b_pil(fasad_pdf):
    doc = fitz.open(fasad_pdf)
    page = doc[0]
    dr = page.get_drawings()
    # B-text position
    b_text_pos = None
    for block in page.get_text('dict').get('blocks', []):
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                if span.get('text', '').strip() == 'B':
                    bbox = span['bbox']
                    b_text_pos = ((bbox[0] + bbox[2]) / 2.0,
                                    (bbox[1] + bbox[3]) / 2.0)
    # Lines nara B-texten
    kandidater = []
    if b_text_pos:
        for d in dr:
            for item in d.get('items', []):
                if item[0] == 'l':
                    p1 = item[1]
                    p2 = item[2]
                    mid = ((p1.x + p2.x) / 2.0, (p1.y + p2.y) / 2.0)
                    dist = math.hypot(mid[0] - b_text_pos[0],
                                       mid[1] - b_text_pos[1])
                    if dist < 50:
                        kandidater.append((dist, p1.x, p1.y, p2.x, p2.y))
    kandidater.sort()
    doc.close()
    return b_text_pos, kandidater[:6]


def kor_en(s, kommun, trakt, block, enhet, rokkanal, taggning):
    print('--- %s: %s %s:%s %s ---' % (taggning, trakt, block, enhet, rokkanal))
    try:
        fast = hamta_fastighet(s, trakt, block, enhet, kommun)
    except Exception as e:
        print('fastighet FEL: %s' % e)
        return
    byggnader = fast.get('byggnader') or []
    byggnader_on = [b for b in byggnader if b.get('on_property')]
    if not byggnader_on:
        print('ingen byggnad on_property')
        return
    byggnad = byggnader_on[0]
    coords_sweref = byggnad.get('coords_sweref') or []
    print('byggnad hornpunkter=%d area=%s' % (len(coords_sweref),
                                                byggnad.get('area_kvm')))
    prod = hamta_510_style(s)
    if not prod:
        print('Contura 510 Style saknas')
        return
    px, py, bw, bh = valj_ostlig(byggnad)
    plac = (px, py)
    print('byggnad bbox w=%.1f h=%.1f, placering (ostlig) x=%.2f y=%.2f'
            % (bw, bh, px, py))
    resp = kor_eldstad(s, kommun, trakt, block, enhet, prod, rokkanal, plac,
                        {'coords_sweref': fast.get('coords_sweref')}, byggnad)
    print('generate status=%s len=%s' % (resp.status_code, len(resp.content)))
    plan, fasad = spara_pdfs(resp, taggning)
    if fasad:
        b_pos, kand = mat_b_pil(fasad)
        print('B-text pos=%s' % (b_pos,))
        for k in kand:
            print(' line: dist=%.1f (%.1f,%.1f) -> (%.1f,%.1f)' % k)
    print('plan=%s fasad=%s' % (plan, fasad))


def main():
    s = ny_session()
    kor_en(s, '0160', 'LAH\u00c4LL', '12', '9', 'utanpaliggande',
             'lahall_utanpa')
    kor_en(s, '0160', 'LAH\u00c4LL', '12', '9', 'invandig',
             'lahall_invandig')
    kor_en(s, '0188', 'MARUM', '8', '32', 'utanpaliggande',
             'marum_utanpa')


if __name__ == '__main__':
    main()
