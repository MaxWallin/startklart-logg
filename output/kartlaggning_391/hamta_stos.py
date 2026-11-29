#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391: lasa stos/rokror-matt per 68-rad, bade ur lokal cache och
genom att hamta anvisnings-PDF fran contura.eu (bara GET, 2 s delay).'''
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, 'cache_pdf')
os.makedirs(CACHE, exist_ok=True)

ANV_DIRS = ['inbox/dop/contura_iav_281', 'inbox/dop/contura']

RE_PATTERNS = [
    (re.compile(r'Anslutningsstos[^.]{0,120}(?P<mm>\d{2,3})\s*mm', re.IGNORECASE), 'anslutningsstos'),
    (re.compile(r'anslut[^.]{0,120}(\u00d8|O\s|diameter)\s*(?P<mm>\d{2,3})\s*mm', re.IGNORECASE), 'anslutning'),
    (re.compile(r'R\u00f6kgasut[^.]{0,120}(?P<mm>\d{2,3})\s*mm', re.IGNORECASE), 'rokgasut'),
    (re.compile(r'Rok?gasut[^.]{0,120}(?P<mm>\d{2,3})\s*mm', re.IGNORECASE), 'rokgasut'),
    (re.compile(r'invandigt?\s+\u00d8\s*(?P<mm>\d{2,3})\s*mm', re.IGNORECASE), 'invandigt'),
    (re.compile(r'(?P<mm>\d{2,3})\s*mm\s+invandigt', re.IGNORECASE), 'invandigt'),
    (re.compile(r'utvandigt?\s+\u00d8\s*(?P<mm>\d{2,3})\s*mm', re.IGNORECASE), 'utvandigt'),
    (re.compile(r'(?P<mm>\d{2,3})\s*mm\s+utvandigt', re.IGNORECASE), 'utvandigt'),
    (re.compile(r'\u00d8\s*(?P<mm>\d{2,3})\s*mm\s+utv', re.IGNORECASE), 'utvandigt'),
]


def las_pdf_text(path):
    import pypdf
    r = pypdf.PdfReader(path)
    chunks = []
    for p in r.pages:
        try:
            chunks.append(p.extract_text() or '')
        except Exception:
            pass
    return '\n'.join(chunks)


_EXCLUDE = (
    'tilluft', 'uteluft', 'uteluftsanslut', 'tillufts', 'f\u00f6rbr\u00e4nningsluft',
    'forbranningsluft', 'f\u00f6rbranningsluft', 'ytterdiameter p\u00e5 67',
    'ytterdiameter p\u00e5 65', 'ytterdiameter \u00d8 67', 'ytterdiameter \u00d8 65',
    'ytterdiameter 67 mm', 'ytterdiameter 65 mm',
)


def hitta_stos_rader(text):
    joined = re.sub(r'\s+', ' ', text)
    out = []
    for m in re.finditer(r'[^.\n]{0,20}(Anslutningsstos|Rokgasut|R\u00f6kgasut)[^.\n]{0,200}', joined, re.IGNORECASE):
        seg = m.group(0).strip()
        low = seg.lower()
        if any(ex in low for ex in _EXCLUDE):
            continue
        # Strippa bort rokgastemperatur-prefix om det kommer fore stos-matt
        hits_mm = re.findall(r'(?<!\d)(\d{2,3})\s*mm', seg)
        if not any(80 <= int(x) <= 250 for x in hits_mm):
            continue
        out.append(seg[:200])
    return out


def hamta(url, dst):
    if os.path.exists(dst):
        return dst
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 StartKlart-session-391'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    if not data.startswith(b'%PDF'):
        raise RuntimeError('ej PDF: %s (borjar med %r)' % (url, data[:8]))
    with open(dst, 'wb') as f:
        f.write(data)
    time.sleep(2.1)
    return dst


def ladda_lokala():
    local = {}
    for d in ANV_DIRS:
        for n in os.listdir(d):
            if n.endswith('.pdf'):
                local[n] = os.path.join(d, n)
    return local


def main():
    with open(os.path.join(ROOT, 'select_68.csv')) as f:
        rows_68 = list(csv.DictReader(f))

    urls_per_pid = {}
    stos_data = {}
    for fn in ['inbox/dop/contura_anvisning.jsonl', 'inbox/dop/contura_anvisning2.jsonl',
               'inbox/dop/contura_anvisning3.jsonl', 'inbox/dop/contura_anvisning4.jsonl',
               'inbox/dop/contura_anvisning_202.jsonl']:
        with open(fn) as fh:
            for line in fh:
                d = json.loads(line)
                pid = d.get('produkt_id')
                url = d.get('kalla_url') or d.get('url')
                if url:
                    urls_per_pid.setdefault(pid, []).append(url)
                if 'rokror_diameter_mm' in d:
                    stos_data.setdefault(pid, {}).setdefault('rokror', d['rokror_diameter_mm'])
                if 'stos_ytterdiameter_mm' in d:
                    stos_data.setdefault(pid, {}).setdefault('stos_ytter', d['stos_ytterdiameter_mm'])

    local = ladda_lokala()
    out_rows = []
    for r in rows_68:
        pid = r['id']
        entry = {
            'id': pid,
            'modell': r['modell'],
            'en_standard': r['en_standard'],
            'dop_nummer': r['dop_nummer'],
            'stos_register': r['stos_ytter'],
            'rokror_register': r['rokror'],
            'kallor': [],
            'rader': [],
            'stos_mm': None,
            'invandigt_utvandigt': None,
        }
        if pid in stos_data:
            sd = stos_data[pid]
            if 'rokror' in sd:
                v = sd['rokror']
                entry['stos_mm'] = v.get('value')
                entry['invandigt_utvandigt'] = 'invandigt'
                entry['rader'].append(v.get('diameter_kalltext', '')[:200])
                entry['kallor'].append('jsonl: rokror_diameter_mm')
            elif 'stos_ytter' in sd:
                v = sd['stos_ytter']
                entry['stos_mm'] = v.get('value')
                entry['invandigt_utvandigt'] = 'utvandigt'
                entry['rader'].append(v.get('diameter_kalltext', '')[:200])
                entry['kallor'].append('jsonl: stos_ytterdiameter_mm')
        pdf_paths = []
        for u in dict.fromkeys(urls_per_pid.get(pid, [])):
            name = u.rsplit('/', 1)[-1]
            if name in local:
                pdf_paths.append(('LOKAL', local[name], u))
                continue
            # cacha
            h = hashlib.sha256(u.encode()).hexdigest()[:16]
            dst = os.path.join(CACHE, h + '_' + name)
            try:
                hamta(u, dst)
                pdf_paths.append(('HAMTAD', dst, u))
            except Exception as e:
                print('FEL hamta', u, e, file=sys.stderr)
        for status, path, u in pdf_paths:
            try:
                text = las_pdf_text(path)
            except Exception as e:
                print('FEL las', path, e, file=sys.stderr)
                continue
            hits = hitta_stos_rader(text)
            if hits:
                entry['kallor'].append('%s: %s' % (status, u))
                for h in hits[:3]:
                    entry['rader'].append(h[:200])
                    low = h.lower()
                    # Val av mm: foredra den som star efter 'utv' eller 'inv'
                    vote = None
                    m_utv = re.search(r'(?<!\d)(\d{2,3})\s*mm\s*utv', h, re.IGNORECASE) or re.search(r'utv[a\u00e4]ndig[t\s]+\u00d8?\s*(?<!\d)(\d{2,3})\s*mm', h, re.IGNORECASE)
                    m_inv = re.search(r'(?<!\d)(\d{2,3})\s*mm\s*inv', h, re.IGNORECASE) or re.search(r'inv[a\u00e4]ndig[t\s]+\u00d8?\s*(?<!\d)(\d{2,3})\s*mm', h, re.IGNORECASE)
                    if m_inv:
                        vote = ('invandigt', int(m_inv.group(1)))
                    elif m_utv:
                        vote = ('utvandigt', int(m_utv.group(1)))
                    else:
                        mall = re.findall(r'(?<!\d)(\d{2,3})\s*mm', h)
                        for v in mall:
                            if 80 <= int(v) <= 250:
                                vote = (None, int(v))
                                break
                    if vote and entry['stos_mm'] is None:
                        entry['invandigt_utvandigt'] = vote[0]
                        entry['stos_mm'] = vote[1]
        out_rows.append(entry)
    with open(os.path.join(ROOT, 'stos_per_rad.json'), 'w') as f:
        json.dump(out_rows, f, ensure_ascii=False, indent=2, default=str)
    kanda = sum(1 for e in out_rows if e['stos_mm'])
    print('KLAR. 68 rader. Stos funnet:', kanda, 'okanda:', 68 - kanda)


if __name__ == '__main__':
    main()
