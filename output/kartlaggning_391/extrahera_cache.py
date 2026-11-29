#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391 steg 4: lasa igenom alla PDF:er i cache_pdf/ och matcha mot
modellerna som saknar stos.'''
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, 'cache_pdf')

# Mapping modell -> cache-fil (prefix i filnamnet)
FIL_MAP = {
    '470T': 'iav_Contura_470T_se.pdf',
    '450T': 'iav_Contura_450_se.pdf',  # delar med 450
    '320': 'iav_contura_320t_320a_global.pdf',
    '510 TL Style': 'iav_contura_510tl_style_global.pdf',
    '556 TL Style': 'iav_contura_556tl_style_global.pdf',
    'i8 Cosi': 'iav_contura_i8_cosi_high_global.pdf',
    '590T': 'iav_contura_590t_style_global.pdf',
    '52T': 'iav_Contura_52T_se.pdf',
    '53': 'iav_Contura_53_se.pdf',
    '54': 'iav_Contura_54_se.pdf',
    '54T': 'iav_Contura_54T_se.pdf',
    '26K': 'iav_Contura_26K_se.pdf',
    'i11': 'iav_Contura_i11_i21_se.pdf',
    'i21': 'iav_Contura_i11_i21_se.pdf',
    'i51': 'iav_Contura_i51_plat_sten_no.pdf',
    '580 Classic': 'iav_Contura_580_630_690_Classic_se.pdf',
    'Allmoge 520': 'iav_Contura_500-serien_se.pdf',
    'Allmoge 521': 'iav_Contura_500-serien_se.pdf',
    'Allmoge 523': 'iav_Contura_500-serien_se.pdf',
    'Allmoge 524': 'iav_Contura_500-serien_se.pdf',
    'Carina 522': 'iav_Contura_500-serien_se.pdf',
    'Sonya 503': 'iav_Contura_500-serien_se.pdf',
    'Duo 103': 'iav_Contura_200-serien_se.pdf',
    'Herrg\u00e5rd Classic 201': 'iav_Contura_200-serien_se.pdf',
    'Rustik 101': 'iav_Contura_200-serien_se.pdf',
    'Safir Classic 205': 'iav_Contura_200-serien_se.pdf',
}


_EXCLUDE = (
    'tilluft', 'uteluft', 'uteluftsanslut', 'tillufts', 'f\u00f6rbr\u00e4nningsluft',
    'forbranningsluft', 'f\u00f6rbranningsluft',
)


def las_pdf_text(path):
    import pypdf
    r = pypdf.PdfReader(path)
    return ' '.join((p.extract_text() or '') for p in r.pages)


def hitta_stos(text):
    joined = re.sub(r'\s+', ' ', text)
    out = []
    for m in re.finditer(r'[^.\n]{0,30}(Anslutningsstos|Rokgasut|R\u00f6kgasut)[^.\n]{0,200}', joined, re.IGNORECASE):
        seg = m.group(0).strip()
        low = seg.lower()
        if any(ex in low for ex in _EXCLUDE):
            continue
        hits_mm = re.findall(r'(?<!\d)(\d{2,3})\s*mm', seg)
        if not any(80 <= int(x) <= 250 for x in hits_mm):
            continue
        out.append(seg[:250])
    return out


def pick_mm(seg):
    m_inv = (re.search(r'(?<!\d)(\d{2,3})\s*mm\s*inv', seg, re.IGNORECASE)
             or re.search(r'inv[a\u00e4]ndig[t\s]+\u00d8?\s*(?<!\d)(\d{2,3})\s*mm', seg, re.IGNORECASE))
    m_utv = (re.search(r'(?<!\d)(\d{2,3})\s*mm\s*utv', seg, re.IGNORECASE)
             or re.search(r'utv[a\u00e4]ndig[t\s]+\u00d8?\s*(?<!\d)(\d{2,3})\s*mm', seg, re.IGNORECASE))
    if m_inv:
        return ('invandigt', int(m_inv.group(1)))
    if m_utv:
        return ('utvandigt', int(m_utv.group(1)))
    for v in re.findall(r'(?<!\d)(\d{2,3})\s*mm', seg):
        if 80 <= int(v) <= 250:
            return (None, int(v))
    return (None, None)


def fil_av_namn(basname):
    for f in os.listdir(CACHE):
        if f.endswith('_' + basname):
            return os.path.join(CACHE, f)
    return None


def main():
    with open(os.path.join(ROOT, 'stos_per_rad.json')) as f:
        rows = json.load(f)
    per_id = {r['id']: r for r in rows}

    # For modeller med delad anvisning: 450T delar med 450
    DELAD = {
        'c7b7b529-cc66-42bf-ad9e-25fc792a874c': '967aa214-ff1d-4943-afb8-575e86e8d14a',  # 450T -> 450
    }

    with open(os.path.join(ROOT, 'select_68.csv')) as f:
        rows_68 = list(csv.DictReader(f))

    uppd = 0
    for r in rows_68:
        pid = r['id']
        rec = per_id.get(pid)
        if rec['stos_mm'] is not None:
            continue
        if pid in DELAD:
            delar = per_id[DELAD[pid]]
            if delar['stos_mm'] is not None:
                rec['stos_mm'] = delar['stos_mm']
                rec['invandigt_utvandigt'] = delar['invandigt_utvandigt']
                rec['kallor'].append('DELAR anvisning: ' + delar['modell'])
                for x in delar['rader'][:2]:
                    rec['rader'].append(x)
                uppd += 1
                continue
        modell = r['modell']
        basname = FIL_MAP.get(modell)
        if not basname:
            continue
        path = fil_av_namn(basname)
        if not path:
            print('SAKNAD CACHE-FIL:', modell, basname, file=sys.stderr)
            continue
        text = las_pdf_text(path)
        hits = hitta_stos(text)
        if not hits:
            # kolla efter andra fraser
            joined = re.sub(r'\s+', ' ', text)
            # for kakelugnar, leta efter "Rokror" eller "diameter" allmant
            for m in re.finditer(r'[^.\n]{0,30}(r\u00f6kr\u00f6r|rokror|diameter)[^.\n]{0,150}', joined, re.IGNORECASE):
                seg = m.group(0)
                low = seg.lower()
                if any(ex in low for ex in _EXCLUDE):
                    continue
                if re.search(r'(?<!\d)\d{2,3}\s*mm', seg) and 'stos' in low:
                    hits.append(seg[:200])
                    break
        if hits:
            rec['kallor'].append('HAMTAD_3: ' + basname)
            for h in hits[:3]:
                rec['rader'].append(h[:200])
            iv, mm = pick_mm(hits[0])
            if mm:
                rec['stos_mm'] = mm
                rec['invandigt_utvandigt'] = iv
                uppd += 1
        else:
            print('INGEN STOS funnen i:', modell, basname, file=sys.stderr)
    with open(os.path.join(ROOT, 'stos_per_rad.json'), 'w') as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    kanda = sum(1 for r in rows if r['stos_mm'])
    print('EFTER STEG 3: kanda=%d okanda=%d (uppd denna gang=%d)' % (kanda, 68 - kanda, uppd))


if __name__ == '__main__':
    main()
