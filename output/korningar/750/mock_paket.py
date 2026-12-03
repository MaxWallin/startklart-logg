# -*- coding: utf-8 -*-
# Mock-generering av paket for 0114 standardfallet (eldstad, invandig rokkanal).
# Session 750 utredning. Inga importer till productionsdata.
import os
import sys
import json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)

from startklart.generators.fasadritning import rita_fasadritning
from startklart.generators.sektionsritning import generate_sektionsritning

# Minimal d-dict: ingen polygon, ingen planskiss.
# 8x10 m sadelstug, vagg 2.5, taklutning 27, invandig rokkanal mitt pa huset.
d = {
    'kommunnamn': 'Upplands Vasby',
    'beteckning': 'GRIMSTA 26:6',
    'langd_m': 10.0,
    'bredd_m': 8.0,
    'vagghojd_m': 2.5,
    'taklutning_grader': 27.0,
    'takform': 'sadeltak',
    'skorsten_x_m': 5.0,
    'skorsten_y_m': 4.0,
    'rokkanal_typ': 'invandig',
    'skorsten_beskrivning': 'Standardskorsten (mock)',
}

out = {'fasad_pdf': None, 'fasad_png': None, 'sektion_png': None,
       'fasad_fel': None, 'meta_utdrag': None}

try:
    pdf_bytes, png_bytes, meta = rita_fasadritning(dict(d))
    pdf_path = os.path.join(HERE, '0114_fasadritning.pdf')
    png_path = os.path.join(HERE, '0114_fasadritning.png')
    with open(pdf_path, 'wb') as f:
        f.write(pdf_bytes)
    with open(png_path, 'wb') as f:
        f.write(png_bytes)
    out['fasad_pdf'] = pdf_path
    out['fasad_png'] = png_path
    out['meta_utdrag'] = {
        'nockhojd_m': meta.get('nockhojd_m'),
        'skorsten_topp_m': meta.get('skorsten_topp_m'),
        'skorsten_over_nock_m': meta.get('skorsten_over_nock_m'),
        'skorsten_over_takbelaggning_m': meta.get('skorsten_over_takbelaggning_m'),
        'nvi_fall': meta.get('nvi_fall'),
        'nvi_min_over_taktackning_m': meta.get('nvi_min_over_taktackning_m'),
        'nvi_min_over_nock_m': meta.get('nvi_min_over_nock_m'),
        'vy_langsida_vagg': meta.get('vy_langsida_vagg'),
        'vy_gavel_vagg': meta.get('vy_gavel_vagg'),
        'sidformat': meta.get('sidformat'),
        'skala_blad_1': meta.get('skala_blad_1'),
        'skala_blad_2': meta.get('skala_blad_2'),
    }
except Exception as e:
    out['fasad_fel'] = '%s: %s' % (type(e).__name__, e)

try:
    sp = os.path.join(HERE, 'generisk_sektionsritning.png')
    generate_sektionsritning(width=8.0, wall_h=2.5, ridge_h=4.6,
                              output_path=sp)
    out['sektion_png'] = sp
except Exception as e:
    out['sektion_png'] = 'FEL: %s: %s' % (type(e).__name__, e)

print(json.dumps(out, ensure_ascii=False, indent=2))
