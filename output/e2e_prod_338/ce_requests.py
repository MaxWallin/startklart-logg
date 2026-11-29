#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 338: CE2 + CE3 via requests mot produktion.
Modell efter scripts/bd_requests_328.py.
'''
import io
import os
import sys
import zipfile

import requests
import fitz
from shapely.geometry import Polygon, Point


BAS = 'https://startklart.ai'
UT = 'output/e2e_prod_338'
KOD = open('lokal_hemligt/pilotkod_e2e.txt').read().strip()


def _klient():
    s = requests.Session()
    r = s.post(BAS + '/api/pilot/kod', json={'kod': KOD}, timeout=15)
    r.raise_for_status()
    return s


def _byggnad(s, kommun_kod, trakt, block, enhet):
    r = s.post(BAS + '/fastighet/search',
               json={'kommun_kod': kommun_kod, 'trakt': trakt,
                     'block': block, 'enhet': enhet}, timeout=60)
    r.raise_for_status()
    data = r.json()
    byggnader = data.get('byggnader') or []
    pa = [b for b in byggnader if b.get('on_property')
          and 'coords_sweref' in b]
    pa.sort(key=lambda b: -b.get('area_kvm', 0))
    if not pa:
        raise SystemExit('STOPP: ingen byggnad pa fastigheten')
    coords = pa[0]['coords_sweref']
    minx = min(p[0] for p in coords)
    miny = min(p[1] for p in coords)
    local = Polygon([(p[0] - minx, p[1] - miny) for p in coords])
    return local


def _contura_i8():
    return {
        'produkt_id': '54a0db16-be2f-4c88-b88f-0d122c5ded0d',
        'tillverkare': 'Contura AB',
        'modell': 'i8',
        'typ': 'braskamin',
        'effekt_kw': '7.0',
        'rokror_diameter_mm': '150',
        'rokgas_temp_c': '389',
        'verkningsgrad': '0.77',
        'vikt_kg': '100',
    }


def _mitt_i_rummet(local_poly):
    minx, miny, maxx, maxy = local_poly.bounds
    cx = (minx + maxx) / 2.0
    cy = (miny + maxy) / 2.0
    return (cx, cy)


def _nara_vagg(local_poly):
    minx, miny, maxx, maxy = local_poly.bounds
    cx = (minx + maxx) / 2.0
    for dy in (0.2, 0.3, 0.5, 1.0):
        px, py = cx, miny + dy
        if local_poly.buffer(0.5).contains(Point(px, py)):
            return (px, py)
    return (cx, (miny + maxy) / 2.0)


def _bygg_fd(kommun_kod, trakt, block, enhet, placement, extra):
    fd = {
        'kommun_kod': kommun_kod,
        'trakt': trakt,
        'block': block or '',
        'enhet': enhet,
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin',
        'rokkanal_typ': 'invandig',
        'byggnadstyp_etjanst': 'enbostadshus',
        'atgard': 'installation',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'placement_x': str(placement[0]),
        'placement_y': str(placement[1]),
    }
    fd.update(_contura_i8())
    fd.update(extra)
    return fd


def _ce2(s):
    poly = _byggnad(s, '0160', 'LAHALL', '12', '9')
    px, py = _nara_vagg(poly)
    fd = _bygg_fd('0160', 'LAHALL', '12', '9', (px, py), {
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
    })
    r = s.post(BAS + '/api/generate/eldstad', data=fd, timeout=180)
    print('CE2 0160 status', r.status_code)
    if r.status_code != 200:
        print('CE2 BODY', r.text[:600])
        raise SystemExit('CE2 fail')
    data = r.json()
    zip_href = data.get('zip') or data.get('zip_href')
    print('CE2 run_id', data.get('run_id'))
    rz = s.get(BAS + '/files/' + zip_href, timeout=120)
    rz.raise_for_status()
    out_zip = os.path.join(UT, 'paket_0160.zip')
    with open(out_zip, 'wb') as fh:
        fh.write(rz.content)
    print('CE2 zip bytes', len(rz.content))
    zf = zipfile.ZipFile(io.BytesIO(rz.content))
    for n in zf.namelist():
        print('CE2 zip-fil', n, zf.getinfo(n).file_size)


def _ce3(s):
    poly = _byggnad(s, '0117', 'MARGRETELUND', '13', '4')
    px, py = _mitt_i_rummet(poly)
    print('CE3 placement mitt (%.2f, %.2f) bounds' % (px, py), poly.bounds)
    fd = _bygg_fd('0117', 'MARGRETELUND', '13', '4', (px, py), {
        'antal_vaningar': '2',
        'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'Vardagsrum',
        'rum_overvaning': 'Sovrum',
        'takform': 'sadeltak',
        'vagghojd_m': '2.5',
        'taklutning_grader': '30',
        'skorsten_over_nock_m': '1.0',
    })
    r = s.post(BAS + '/api/generate/eldstad', data=fd, timeout=180)
    print('CE3 0117 status', r.status_code)
    if r.status_code != 200:
        print('CE3 BODY', r.text[:800])
        raise SystemExit('CE3 fail')
    data = r.json()
    zip_href = data.get('zip') or data.get('zip_href')
    print('CE3 run_id', data.get('run_id'))
    rz = s.get(BAS + '/files/' + zip_href, timeout=120)
    rz.raise_for_status()
    out_zip = os.path.join(UT, 'paket_0117.zip')
    with open(out_zip, 'wb') as fh:
        fh.write(rz.content)
    print('CE3 zip bytes', len(rz.content))
    zf = zipfile.ZipFile(io.BytesIO(rz.content))
    plan_pdf = None
    for n in zf.namelist():
        print('CE3 zip-fil', n, zf.getinfo(n).file_size)
        if 'Planritning' in n and n.lower().endswith('.pdf'):
            plan_pdf = n
    assert plan_pdf, 'CE3: planritning saknas i zip'
    out_pdf = os.path.join(UT, '0117_planritning.pdf')
    with zf.open(plan_pdf) as src, open(out_pdf, 'wb') as out:
        out.write(src.read())
    doc = fitz.open(out_pdf)
    text = ''
    for p in doc:
        text += p.get_text()
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(os.path.join(UT, '0117_planritning.png'))
    # 4x zoom runt eldstaden - mittpunkten pa sidan som fallback
    page = doc[0]
    w, h = page.rect.width, page.rect.height
    # zoom nedre halften och mitten (bild av planritningen)
    clip = fitz.Rect(w * 0.25, h * 0.30, w * 0.75, h * 0.75)
    mat = fitz.Matrix(4, 4)
    zoom_pix = page.get_pixmap(matrix=mat, clip=clip)
    zoom_pix.save(os.path.join(UT, '0117_eldstad_zoom.png'))
    doc.close()

    with open(os.path.join(UT, '0117_planritning_text.txt'),
              'w', encoding='utf-8') as f:
        f.write(text)
    print('CE3 PDF text len:', len(text))
    # Kontroller
    print('CHECK VARDAGSRUM:',
          'VARDAGSRUM' in text.upper())
    print('CHECK Avstand till vagg:',
          'Avst\u00e5nd till v\u00e4gg' in text or
          'Avst\u00e5nd till v\u00e4gg'.lower() in text.lower())
    # Ingen rad bara 'E'
    rader = [l.strip() for l in text.split('\n')]
    e_bara = [i for i, l in enumerate(rader) if l == 'E']
    print('CHECK ingen rad bara E:', not e_bara, 'tr\u00e4ffar=', e_bara)


def _ce3_js():
    r = requests.get(BAS + '/static/js/eldstad.js', timeout=30)
    r.raise_for_status()
    txt = r.text
    print('CE3 JS bytes:', len(txt))
    print('CHECK nordv:', 'nordv' in txt)
    print('CHECK sydost:', 'sydost' in txt)
    print('CHECK (rg + 180):',
          '(rg + 180)' in txt or '(rg+180)' in txt or 'rg + 180' in txt)


def main():
    os.makedirs(UT, exist_ok=True)
    s = _klient()
    _ce2(s)
    _ce3(s)
    _ce3_js()
    print('CE_REQUESTS OK')


if __name__ == '__main__':
    main()
