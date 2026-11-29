#!/usr/bin/env python3
'''Session 449: LAHALL 12:9 (0160) med skorsten pa ratt sida, pilar som
klipps vid vagg, hojdreglagen och rivning med vald byggnad.'''
import os
import zipfile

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


def kor_eldstad(s, kommun, trakt, block, enhet, prod, rokkanal, placering):
    d = {
        'kommun_kod': kommun, 'trakt': trakt, 'block': block, 'enhet': enhet,
        'tillverkare': prod['varumarke'], 'modell': prod['modell'],
        'produkt_id': prod['produkt_id'],
        'rokkanal_typ': rokkanal,
        'montor_firma': 'Testfirma AB', 'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567', 'montor_epost': 'test@example.com',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'tilluftsintag_grannhus': 'Ja',
        'rum_namn': 'Vardagsrum',
        'placement_x': str(placering[0]),
        'placement_y': str(placering[1]),
        'innervagg_finns': 'nej',
        'eld_riktning_grad': '270',
        'takform': 'sadeltak', 'vagghojd_m': '2.7',
        'taklutning_grader': '27',
        'rokkanal_fasad': '0',
        'rokkanal_position': '0.5',
        'skorsten_over_nock_m': '1.0',
    }
    r = s.post(BAS + '/api/generate/eldstad', data=d, timeout=600)
    return r


def spara_pdfs(resp, prefix):
    if resp.status_code != 200:
        print('FEL %s status=%s detail=%s' % (prefix, resp.status_code,
                                                resp.text[:400]))
        return None, None
    body = resp.json()
    zip_rel = body.get('zip')
    output_root = os.path.abspath(
        os.path.join(UT, '..', '..', 'startklart', 'output'))
    zp = os.path.join(output_root, zip_rel)
    print(' zip=%s' % zp)
    z = zipfile.ZipFile(zp)
    plan = fasad = None
    for n in z.namelist():
        if 'Planritning' in n:
            plan = os.path.join(UT, prefix + '_planritning.pdf')
            with open(plan, 'wb') as f:
                f.write(z.read(n))
        elif 'fasad' in n.lower() or 'Fasad' in n:
            fasad = os.path.join(UT, prefix + '_fasadritning.pdf')
            with open(fasad, 'wb') as f:
                f.write(z.read(n))
    return plan, fasad


def kor_en(s, kommun, trakt, block, enhet, rokkanal, taggning):
    print('--- %s: %s %s:%s %s ---' % (taggning, trakt, block, enhet, rokkanal))
    try:
        fast = hamta_fastighet(s, trakt, block, enhet, kommun)
    except Exception as e:
        print('fastighet FEL: %s' % e)
        return
    byggnader = [b for b in (fast.get('byggnader') or [])
                 if b.get('on_property')]
    if not byggnader:
        print('ingen byggnad on_property')
        return
    byggnad = byggnader[0]
    coords = byggnad.get('coords_sweref') or []
    if not coords:
        print('ingen sweref')
        return
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    bw = max(xs) - min(xs)
    bh = max(ys) - min(ys)
    # ostlig placering lokalt
    px = bw - 0.8
    py = bh / 2.0
    print('bbox w=%.1f h=%.1f, placering (ostlig) x=%.2f y=%.2f'
            % (bw, bh, px, py))
    prod = hamta_510_style(s)
    if not prod:
        print('Contura 510 Style saknas')
        return
    resp = kor_eldstad(s, kommun, trakt, block, enhet, prod, rokkanal,
                        (px, py))
    print('generate status=%s' % resp.status_code)
    plan, fasad = spara_pdfs(resp, taggning)
    print('plan=%s fasad=%s' % (plan, fasad))


def main():
    s = ny_session()
    kor_en(s, '0160', 'LAH\u00c4LL', '12', '9', 'utanpaliggande',
             'lahall_utanpa')
    kor_en(s, '0160', 'LAH\u00c4LL', '12', '9', 'invandig',
             'lahall_invandig')


if __name__ == '__main__':
    main()
