# -*- coding: utf-8 -*-
'''BNW 760: rendera PNG 100 dpi fran varje PDF-sida, jamfor matt mot
2026-11-23-paketet, skriv kontrollsammanstallning.'''
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'output', 'exempelpaket_760')
GAMMAL = os.path.join(ROOT, 'output', 'utskick_2026-11-23', 'lahall')


def sha1(path):
    with open(path, 'rb') as fh:
        return hashlib.sha1(fh.read()).hexdigest()


def pdf_text(path):
    import pymupdf
    doc = pymupdf.open(path)
    parts = []
    for sida in doc:
        parts.append(sida.get_text('text'))
    doc.close()
    return '\n'.join(parts)


def render_png(path, prefix, dpi=100):
    import pymupdf
    doc = pymupdf.open(path)
    ut = []
    for i, sida in enumerate(doc, 1):
        mat = pymupdf.Matrix(dpi / 72.0, dpi / 72.0)
        pix = sida.get_pixmap(matrix=mat)
        suffix = '' if doc.page_count == 1 else '_blad%d' % i
        p = prefix + suffix + '.png'
        with open(p, 'wb') as fh:
            fh.write(pix.tobytes('png'))
        ut.append(p)
    doc.close()
    return ut


RE_PLAN_AVST = re.compile(
    r'Avst(?:[ao\u00e5]nd|a\u00e5nd)[^\n]*till[^\n]*v(?:[ao\u00e4a]|a\u00e4)gg[^\n]{0,80}',
    re.IGNORECASE)
RE_CCNOCK = re.compile(r'cc[^\n]*nock[^\n]{0,60}', re.IGNORECASE)
RE_SKORSTEN_OVER = re.compile(
    r'(skorsten|r[o\u00f6]k(r[o\u00f6]r)?)[^\n]*(?:\u00f6ver|over)[^\n]{0,80}', re.IGNORECASE)
RE_TOPP = re.compile(r'(topp|h\u00f6jd|hojd)[^\n]{0,60}', re.IGNORECASE)


def leta_rader(text, moster):
    rader = []
    for m in moster.finditer(text):
        s = m.group(0).strip()
        if s not in rader:
            rader.append(s)
    return rader


def main():
    pdfs = [n for n in sorted(os.listdir(OUT)) if n.endswith('.pdf')]
    bild_mapp = os.path.join(OUT, 'png')
    os.makedirs(bild_mapp, exist_ok=True)
    jamforelse = []

    for n in pdfs:
        p = os.path.join(OUT, n)
        storlek = os.path.getsize(p)
        hashv = sha1(p)
        import pymupdf
        doc = pymupdf.open(p)
        sidor = doc.page_count
        doc.close()
        prefix = os.path.join(bild_mapp, os.path.splitext(n)[0])
        bilder = render_png(p, prefix, dpi=100)
        text = pdf_text(p)

        rad = {
            'namn': n,
            'storlek_ny': storlek,
            'sha1_ny': hashv,
            'sidor': sidor,
            'png': [os.path.relpath(b, OUT) for b in bilder],
            'planritning_avstand_text': leta_rader(text, RE_PLAN_AVST),
            'cc_skorsten_nock_text': leta_rader(text, RE_CCNOCK),
            'skorsten_over_taktackning_text': leta_rader(text, RE_SKORSTEN_OVER),
            'skorsten_hojd_rader': leta_rader(text, RE_TOPP),
        }

        gammal = os.path.join(GAMMAL, n)
        if os.path.exists(gammal):
            rad['storlek_gammal'] = os.path.getsize(gammal)
            rad['sha1_gammal'] = sha1(gammal)
            rad['andrad'] = rad['sha1_ny'] != rad['sha1_gammal']
            text_gammal = pdf_text(gammal)
            rad['planritning_avstand_text_gammal'] = leta_rader(text_gammal, RE_PLAN_AVST)
            rad['cc_skorsten_nock_text_gammal'] = leta_rader(text_gammal, RE_CCNOCK)
            rad['skorsten_over_taktackning_text_gammal'] = leta_rader(text_gammal, RE_SKORSTEN_OVER)
            rad['skorsten_hojd_rader_gammal'] = leta_rader(text_gammal, RE_TOPP)
        else:
            rad['storlek_gammal'] = None
            rad['sha1_gammal'] = None
            rad['andrad'] = None

        jamforelse.append(rad)

    utfil = os.path.join(OUT, 'jamforelse.json')
    with open(utfil, 'w', encoding='utf-8') as fh:
        json.dump(jamforelse, fh, indent=2, ensure_ascii=False)
    print('OK jamforelse.json skrivet')
    for r in jamforelse:
        print()
        print(r['namn'], 'sidor=%d storlek=%d  andrad=%s'
              % (r['sidor'], r['storlek_ny'], r.get('andrad')))


if __name__ == '__main__':
    main()
