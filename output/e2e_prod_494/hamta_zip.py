#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import zipfile
import subprocess

import requests

UT = os.path.dirname(os.path.abspath(__file__))
import json
with open(os.path.join(UT, 'resultat.json'), 'r', encoding='utf-8') as f:
    d = json.load(f)
zip_href = d['dator']['zip_href']

zip_path = os.path.join(UT, 'paket.zip')
r = requests.get(zip_href, timeout=120)
r.raise_for_status()
with open(zip_path, 'wb') as f:
    f.write(r.content)

names = []
with zipfile.ZipFile(zip_path) as zf:
    names = zf.namelist()
    for n in names:
        low = n.lower()
        if ('fasad' in low) and low.endswith('.pdf'):
            dst = os.path.join(UT, 'fasad.pdf')
            with zf.open(n) as src, open(dst, 'wb') as o:
                o.write(src.read())

with open(os.path.join(UT, 'zip.txt'), 'w', encoding='utf-8') as f:
    for n in names:
        f.write(n + '\n')

print('ZIP namnlista:')
for n in names:
    print(' ', n)

# PDF -> PNG 120 dpi
import fitz  # PyMuPDF
fasad_pdf = os.path.join(UT, 'fasad.pdf')
doc = fitz.open(fasad_pdf)
page = doc[0]
mat = fitz.Matrix(120 / 72.0, 120 / 72.0)
pm = page.get_pixmap(matrix=mat)
pm.save(os.path.join(UT, 'fasad_prod.png'))
doc.close()
print('fasad_prod.png sparad')
