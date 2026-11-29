#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391 step 2: for de 41 okanda, prova explicita anvisningsfiler fran
sitemap (contura.eu). Spara utdrag per modell.'''
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, 'cache_pdf')
os.makedirs(CACHE, exist_ok=True)

# Modell -> lista med URL-kandidater (laggs till i prioritetsordning)
KANDIDATER = {
    '26K': ['https://www.contura.eu/download/18.5c6c4c51a01f8150002c7/1541670048456/iav_Contura_26k_se.pdf'],
    '26T': ['https://www.contura.eu/download/18.df0648a1665f384bb9ab0/1541670055088/iav_Contura_26t_h_se.pdf',
            'https://www.contura.eu/download/18.df0648a1665f384bb9ab1/1541670056088/iav_Contura_26t_l_se.pdf'],
    '320': [],  # soker via sitemap
    '330': [],
    '450T': [],  # anvander 450 anvisning
    '470T': [],
    '480': [],
    '510 TL Style': [],
    '52T': [],
    '53': [],
    '54': [],
    '54T': [],
    '556 TL Style': [],
    '580 Classic': [],
    '586': [],
    '590T': [],
    '610 Style': [],
    '690 Style': [],
    'Allmoge 520': [],
    'Allmoge 521': [],
    'Allmoge 523': [],
    'Allmoge 524': [],
    'Carina 522': [],
    'Duo 103': [],
    'Herrg\u00e5rd Classic 201': [],
    'Rustik 101': [],
    'Safir Classic 205': [],
    'Sonya 503': [],
    'i11': [],
    'i21': [],
    'i51': [],
    'i6': [],
    'i8 B': [],
    'i8 Cosi': [],
    'i8 FS': [],
    'i8 FS L': [],
    'i8 W': [],
}


def hamta(url, dst):
    if os.path.exists(dst):
        return dst
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 StartKlart-session-391'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    if not data.startswith(b'%PDF'):
        raise RuntimeError('ej PDF: ' + url)
    with open(dst, 'wb') as f:
        f.write(data)
    time.sleep(2.1)
    return dst


def las_pdf_text(path):
    import pypdf
    r = pypdf.PdfReader(path)
    return '\n'.join((p.extract_text() or '') for p in r.pages)


_EXCLUDE = (
    'tilluft', 'uteluft', 'uteluftsanslut', 'tillufts', 'f\u00f6rbr\u00e4nningsluft',
    'forbranningsluft',
)


def hitta_stos(text):
    joined = re.sub(r'\s+', ' ', text)
    out = []
    for m in re.finditer(r'[^.\n]{0,20}(Anslutningsstos|Rokgasut|R\u00f6kgasut)[^.\n]{0,200}', joined, re.IGNORECASE):
        seg = m.group(0).strip()
        low = seg.lower()
        if any(ex in low for ex in _EXCLUDE):
            continue
        hits_mm = re.findall(r'(?<!\d)(\d{2,3})\s*mm', seg)
        if not any(80 <= int(x) <= 250 for x in hits_mm):
            continue
        out.append(seg[:200])
    return out


def hitta_mm(seg):
    m_utv = re.search(r'(?<!\d)(\d{2,3})\s*mm\s*utv', seg, re.IGNORECASE) or re.search(r'utv[a\u00e4]ndig[t\s]+\u00d8?\s*(?<!\d)(\d{2,3})\s*mm', seg, re.IGNORECASE)
    m_inv = re.search(r'(?<!\d)(\d{2,3})\s*mm\s*inv', seg, re.IGNORECASE) or re.search(r'inv[a\u00e4]ndig[t\s]+\u00d8?\s*(?<!\d)(\d{2,3})\s*mm', seg, re.IGNORECASE)
    if m_inv:
        return ('invandigt', int(m_inv.group(1)))
    if m_utv:
        return ('utvandigt', int(m_utv.group(1)))
    mall = re.findall(r'(?<!\d)(\d{2,3})\s*mm', seg)

    for v in mall:
        if 80 <= int(v) <= 250:
            return (None, int(v))
    return (None, None)


def sok_sitemap(modell):
    try:
        with open(os.path.join(ROOT, 'sitemap_iav_urls.json')) as f:
            urls = json.load(f)
    except Exception:
        return []
    hits = []
    m_low = modell.lower()
    # ta bort TL Style etc -> huvudord
    for u in urls:
        name = u.rsplit('/', 1)[-1].lower()
        # specialregler per modell
        if modell == '320' and ('320t_320a' in name or 'contura_320' in name) and '_se' in name:
            hits.append(u)
        elif modell == '330' and '330' in name and ('_se' in name or '_global' in name):
            hits.append(u)
        elif modell == '510 TL Style' and '510tl' in name and '_global' in name:
            hits.append(u)
        elif modell == '556 TL Style' and '556tl' in name and '_global' in name:
            hits.append(u)
        elif modell == '586' and '586' in name and '_global' in name:
            hits.append(u)
        elif modell == '610 Style' and 'contura_610_style' in name and 'ag' not in name and '_global' in name:
            hits.append(u)
        elif modell == '690 Style' and 'contura_690_style' in name and 'ag' not in name and '_global' in name:
            hits.append(u)
        elif modell == 'i51' and 'i51' in name:
            hits.append(u)
        elif modell == 'i6' and 'contura_i6' in name and '_se' in name:
            hits.append(u)
        elif modell == 'i8 B' and 'mycube_i8_b' in name:
            hits.append(u)
        elif modell == 'i8 Cosi' and 'i8_cosi_high' in name:
            hits.append(u)
        elif modell == 'i8 FS' and 'mycube_i8_fs_global' in name:
            hits.append(u)
        elif modell == 'i8 FS L' and 'mycube_i8_fs_l_r' in name:
            hits.append(u)
        elif modell == 'i8 W' and 'mycube_i8_w' in name:
            hits.append(u)
    # ta bort dubbletter
    seen = []
    for u in hits:
        if u not in seen:
            seen.append(u)
    return seen[:3]


def main():
    with open(os.path.join(ROOT, 'select_68.csv')) as f:
        rows_68 = list(csv.DictReader(f))
    # Las befintligt resultat
    with open(os.path.join(ROOT, 'stos_per_rad.json')) as f:
        stos_rader = json.load(f)
    per_id = {r['id']: r for r in stos_rader}
    # for varje okand rad, prova kandidater
    for r in rows_68:
        pid = r['id']
        rec = per_id.get(pid)
        if rec['stos_mm'] is not None:
            continue
        modell = r['modell']
        urls = list(KANDIDATER.get(modell, []))
        urls += sok_sitemap(modell)
        if not urls:
            continue
        for u in urls:
            name = u.rsplit('/', 1)[-1]
            h = hashlib.sha256(u.encode()).hexdigest()[:16]
            dst = os.path.join(CACHE, h + '_' + name)
            try:
                hamta(u, dst)
            except Exception as e:
                print('FEL hamta', modell, u, e, file=sys.stderr)
                continue
            try:
                text = las_pdf_text(dst)
            except Exception as e:
                print('FEL las', dst, e, file=sys.stderr)
                continue
            hits = hitta_stos(text)
            if hits:
                rec['kallor'].append('HAMTAD_2: ' + u)
                for h2 in hits[:3]:
                    rec['rader'].append(h2[:200])
                    iv, mm = hitta_mm(h2)
                    if rec['stos_mm'] is None and mm:
                        rec['stos_mm'] = mm
                        rec['invandigt_utvandigt'] = iv
                break
    with open(os.path.join(ROOT, 'stos_per_rad.json'), 'w') as f:
        json.dump(stos_rader, f, ensure_ascii=False, indent=2)
    kanda = sum(1 for r in stos_rader if r['stos_mm'])
    print('EFTER STEG 2:', kanda, 'kanda,', 68 - kanda, 'okanda')


if __name__ == '__main__':
    main()
