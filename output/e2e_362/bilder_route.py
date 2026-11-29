#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 362 FI: planritning via /api/generate/eldstad.

Hamtar byggnad fran /fastighet/search, bygger formdata,
anropar /api/generate/eldstad, laddar ner zip:en, extraherar
2_Planritning.pdf, renderar PNG via PyMuPDF. Analyserar att
eldstad, omrade A och innervaggar ligger INOM byggnaden.
'''
import io
import json
import os
import sys
import zipfile

import pymupdf
import requests

_BAS = 'http://localhost:8000'
_UT = os.path.dirname(os.path.abspath(__file__))
_CONTURA_I8 = '54a0db16-be2f-4c88-b88f-0d122c5ded0d'


def _hamta_byggnad(kommun_kod, trakt, block, enhet):
    r = requests.post(_BAS + '/fastighet/search',
                       json={'kommun_kod': kommun_kod, 'trakt': trakt,
                             'block': block, 'enhet': enhet}, timeout=120)
    r.raise_for_status()
    d = r.json()
    byggnader = [b for b in d.get('byggnader') or [] if b.get('on_property')]
    byggnader.sort(key=lambda b: -(b.get('area_kvm') or 0))
    if not byggnader:
        raise SystemExit('ingen on_property-byggnad for %s' % kommun_kod)
    b = byggnader[0]
    cs = b.get('coords_sweref', [])
    xs = [c[0] for c in cs]
    ys = [c[1] for c in cs]
    minx, miny, maxx, maxy = min(xs), min(ys), max(xs), max(ys)
    return {
        'center_lat': b['center'][0], 'center_lon': b['center'][1],
        'bw': maxx - minx, 'bh': maxy - miny, 'area': b.get('area_kvm'),
    }


def _bygg_formdata(kommun_kod, trakt, block, enhet, byggnad, placement, inv):
    px, py = placement
    fd = {
        'kommun_kod': kommun_kod, 'kommun': 'placeholder',
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'Vardagsrum', 'rum_overvaning': '',
        'produkt_id': _CONTURA_I8,
        'tillverkare': 'Contura', 'modell': 'i8', 'typ': 'braskamin',
        'rokkanal_typ': 'invandig', 'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Kontakt',
        'montor_telefon': '070-000 00 00',
        'montor_epost': 'info@startklart.ai',
        'rokror_diameter_mm': '150',
        'innervagg_finns': inv.get('innervagg_finns', 'nej'),
        'innervagg_sidor': ','.join(inv.get('sidor') or []),
        'innervagg_brannbar': inv.get('brannbar', ''),
        'building_lat': '%.7f' % byggnad['center_lat'],
        'building_lon': '%.7f' % byggnad['center_lon'],
        'placement_x': '%.3f' % px,
        'placement_y': '%.3f' % py,
        'eld_riktning_grad': '270',
    }
    return fd


def _kor(kommun_kod, trakt, block, enhet, placering, inv, utnamn):
    print('== %s %s %s:%s %s ==' % (
        kommun_kod, trakt, block, enhet, utnamn))
    byggnad = _hamta_byggnad(kommun_kod, trakt, block, enhet)
    print('byggnad bw=%.1f bh=%.1f area=%.1f' % (
        byggnad['bw'], byggnad['bh'], byggnad['area']))
    if placering == 'vast':
        px, py = 1.5, byggnad['bh'] / 2.0
    elif placering == 'mitt':
        px, py = byggnad['bw'] / 2.0, byggnad['bh'] / 2.0
    else:
        raise SystemExit('okand placering: %s' % placering)
    fd = _bygg_formdata(kommun_kod, trakt, block, enhet, byggnad,
                        (px, py), inv)
    r = requests.post(_BAS + '/api/generate/eldstad', data=fd, timeout=300)
    print('status=%s' % r.status_code)
    if r.status_code != 200:
        print('body: ' + r.text[:800])
        raise SystemExit('fel')
    j = r.json()
    zip_rel = j.get('zip')
    zip_bytes_meta = j.get('zip_bytes') or 0
    print('zip=%s zip_bytes=%s' % (zip_rel, zip_bytes_meta))
    r2 = requests.get(_BAS + '/files/' + zip_rel, timeout=180)
    r2.raise_for_status()
    zb = r2.content
    with open(os.path.join(_UT, utnamn + '.zip'), 'wb') as fh:
        fh.write(zb)
    zf = zipfile.ZipFile(io.BytesIO(zb))
    namn_pdf = None
    for n in zf.namelist():
        if 'Planritning' in n and n.endswith('.pdf'):
            namn_pdf = n
            break
    if namn_pdf is None:
        raise SystemExit('ingen Planritning i zip: ' + str(zf.namelist()))
    pdf_bytes = zf.read(namn_pdf)
    pdf_path = os.path.join(_UT, utnamn + '.pdf')
    with open(pdf_path, 'wb') as fh:
        fh.write(pdf_bytes)
    png_path = os.path.join(_UT, utnamn + '.png')
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(png_path)
    print('OK %s.pdf %s.png (%d bytes)' % (
        utnamn, utnamn, os.path.getsize(png_path)))
    return pdf_path, png_path, zip_bytes_meta


if __name__ == '__main__':
    inv_ja = {'innervagg_finns': 'ja',
              'sidor': ['framfor', 'vanster'], 'brannbar': 'ja'}
    _kor('0160', 'LAH\u00c4LL', '12', '9', 'vast', inv_ja,
         'plan_0160_vast')
    _kor('0160', 'LAH\u00c4LL', '12', '9', 'mitt', inv_ja,
         'plan_0160_mitt')
    _kor('0117', 'MARGRETELUND', '13', '4', 'mitt', inv_ja,
         'plan_0117_mitt')
    print('KLART')
