#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Generera txt-guider till output/kartlaggning_749/ for 0184/0183/0139/0187.

En txt-fil per kommun: en rad per steg (RUBRIK + text + tabellrader).
'''
import io
import os
import sys
import tempfile

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas as _c

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, _REPO)

from startklart.kommuner.profil import rensa_cache, las_profil
from startklart.generators.kundguide import _bygg_steg

_UT = os.path.join(_REPO, 'output', 'kartlaggning_749')
os.makedirs(_UT, exist_ok=True)

_KODER = ['0184', '0183', '0139', '0187']


def _gor_pdf():
    buf = io.BytesIO()
    c = _c.Canvas(buf, pagesize=A4)
    c.drawString(100, 700, 'test')
    c.save()
    return buf.getvalue()


def _dokument(tmp_path):
    pdf = _gor_pdf()
    filer = {
        'situationsplan': 'situationsplan.pdf',
        'planritning': 'planritning.pdf',
        'kontrollplan': 'kontrollplan.pdf',
        'dop_eldstad': 'dop_eldstad.pdf',
        'dop_skorsten': 'dop_skorsten.pdf',
        'fasad': 'fasadritning_1.pdf',
    }
    paths = {}
    for k, namn in filer.items():
        p = os.path.join(tmp_path, namn)
        with open(p, 'wb') as fh:
            fh.write(pdf)
        paths[k] = p
    return paths


def _arcname_map():
    return {
        'situationsplan.pdf': '1_Situationsplan.pdf',
        'planritning.pdf': '2_Planritning.pdf',
        'dop_eldstad.pdf': '3_Prestandadeklaration_eldstad.pdf',
        'dop_skorsten.pdf': '3b_Prestandadeklaration_skorsten.pdf',
        'kontrollplan.pdf': '4_Kontrollplan.pdf',
        'fasadritning_1.pdf': '5_Fasadritning.pdf',
    }


def _strip_html(s):
    import re
    return re.sub(r'<[^>]+>', '', s or '')


def _steg_text(steg):
    rader = []
    for i, s in enumerate(steg, 1):
        if not isinstance(s, dict):
            continue
        rubrik = s.get('rubrik') or ''
        text = _strip_html(s.get('text') or '')
        rader.append('%d. %s' % (i, rubrik))
        if text:
            rader.append('   %s' % text)
        tab = s.get('tabell')
        if tab and tab.get('rader'):
            huvud = tab.get('huvud') or ('', '')
            rader.append('   [%s | %s]' % huvud)
            for r in tab['rader']:
                if len(r) < 2:
                    continue
                e = r[0]
                v = r[1]
                if isinstance(v, list):
                    namn = []
                    for f in v:
                        if isinstance(f, str):
                            namn.append(f)
                        elif isinstance(f, dict):
                            namn.append(f.get('text') or str(f))
                    v = ', '.join(namn)
                v = _strip_html(str(v))
                rader.append('   - %s: %s' % (e, v))
        rader.append('')
    return '\n'.join(rader).rstrip() + '\n'


def main():
    rensa_cache()
    tmp = tempfile.mkdtemp(prefix='kg_749_')
    dok = _dokument(tmp)
    for kod in _KODER:
        try:
            p = las_profil(kod)
        except Exception as e:
            print('%s SKIP (%s)' % (kod, e))
            continue
        steg, _ej = _bygg_steg(
            kod, 'eldstad', dok, _arcname_map(), [],
            rokkanal_typ='invandig', kundflode=True, firma='Testfirma AB',
        )
        ut = os.path.join(_UT, 'guide_%s.txt' % kod)
        with open(ut, 'w', encoding='utf-8') as fh:
            fh.write('# kundguide %s %s\n\n' % (kod, p.get('namn', '')))
            fh.write(_steg_text(steg))
        print('%s OK -> %s' % (kod, os.path.basename(ut)))


if __name__ == '__main__':
    main()
