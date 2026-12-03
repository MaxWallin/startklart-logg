#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Generera 18 kundguider for 748 BMM.5 via generate_kundguide mot profilerna.'''
import io
import os
import sys
import tempfile

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas as _c

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, _REPO)

from startklart.kommuner.profil import rensa_cache, las_profil
from startklart.generators.kundguide import generate_kundguide

_UT = os.path.join(_REPO, 'output', 'kartlaggning_748')
os.makedirs(_UT, exist_ok=True)

_KODER = [
    '0114', '0115', '0117', '0123', '0139', '0160', '0162', '0163',
    '0183', '0184', '0186', '0187', '0188', '0191', '0380',
    '2321', '2380', '2580',
]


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
        'dop_eldstad': 'prestandadeklaration_eldstad.pdf',
        'dop_skorsten': 'prestandadeklaration_skorsten.pdf',
        'fasad': 'fasadritning_1.pdf',
    }
    paths = {}
    for k, namn in filer.items():
        p = os.path.join(tmp_path, namn)
        with open(p, 'wb') as f:
            f.write(pdf)
        paths[k] = p
    return paths


def _arcname_map():
    return {
        'situationsplan.pdf': '1_Situationsplan.pdf',
        'planritning.pdf': '2_Planritning.pdf',
        'prestandadeklaration_eldstad.pdf':
            '3_Prestandadeklaration_eldstad.pdf',
        'prestandadeklaration_skorsten.pdf':
            '3b_Prestandadeklaration_skorsten.pdf',
        'kontrollplan.pdf': '4_Kontrollplan.pdf',
        'fasadritning_1.pdf': '5_Fasadritning.pdf',
    }


def main():
    rensa_cache()
    tmp = tempfile.mkdtemp(prefix='kg_748_')
    dok = _dokument(tmp)
    for kod in _KODER:
        try:
            p = las_profil(kod)
        except Exception as e:
            print('%s SKIP (%s)' % (kod, e))
            continue
        namn = p.get('namn', kod)
        ut = os.path.join(_UT, 'kundguide_%s.pdf' % kod)
        try:
            path, ej = generate_kundguide(
                kommun_kod=kod,
                arendetyp='eldstad',
                kommunnamn=namn,
                etjanst_url='',
                etjanst_falt=[],
                dokument=dok,
                output_path=ut,
                beteckning='TEST 1:1',
                noter=None,
                arcname_map=_arcname_map(),
                montor_namn='',
                montor_firma='Testfirma AB',
                montor_tel='',
                montor_epost='',
                zip_filnamn=list(_arcname_map().values()),
                rokkanal_typ='invandig',
                kundflode=True,
            )
            print('%s OK -> %s' % (kod, os.path.basename(path)))
        except Exception as e:
            print('%s FAIL %s' % (kod, e))


if __name__ == '__main__':
    main()
