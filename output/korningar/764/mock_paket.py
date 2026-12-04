# -*- coding: utf-8 -*-
# Session 764: mock av fasadritningen med och utan taktackningsmaterial.
# Baserad pa output/korningar/750/mock_paket.py.
import os
import sys
import json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)

from startklart.generators.fasadritning import rita_fasadritning

BASE = {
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


def rita(namn, extra):
    d = dict(BASE)
    d.update(extra)
    pdf_bytes, png_bytes, meta = rita_fasadritning(dict(d))
    pdf_path = os.path.join(HERE, namn + '.pdf')
    png_path = os.path.join(HERE, namn + '.png')
    with open(pdf_path, 'wb') as fh:
        fh.write(pdf_bytes)
    with open(png_path, 'wb') as fh:
        fh.write(png_bytes)
    return {
        'pdf': pdf_path,
        'png': png_path,
        'pdf_sha': __sha(pdf_bytes),
        'png_sha': __sha(png_bytes),
        'sidor': meta.get('sidformat'),
    }


def __sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()[:16]


out = {
    'utan': rita('fasad_utan', {}),
    'med': rita('fasad_med', {'taktackningsmaterial': 'Betongpannor'}),
}
print(json.dumps(out, ensure_ascii=False, indent=2))
