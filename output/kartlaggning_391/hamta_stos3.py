#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391 steg 3: hamta ytterligare anvisningar for de aterstaende modellerna.
Delade anvisningar: 450 -> 450T (samma PDF). Specialfall.'''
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


MOD_URL = {
    '470T': 'https://www.contura.eu/download/18.df0648a1665f384bb9b08/1541686945985/iav_Contura_470T_se.pdf',
    '320': 'https://www.contura.eu/download/18.2a48863516fafef281a5204/1793092786595/iav_contura_320t_320a_global.pdf',
    '510 TL Style': 'https://www.contura.eu/download/18.2454657e177887517b51f53/1788430943973/iav_contura_510tl_style_global.pdf',
    '556 TL Style': 'https://www.contura.eu/download/18.2454657e177887517b51f54/1788430944087/iav_contura_556tl_style_global.pdf',
    'i8 Cosi': 'https://www.contura.eu/download/18.741cb2161771c39fba0689a/1793092844468/iav_contura_i8_cosi_high_global.pdf',
    '590T': 'https://www.contura.eu/download/18.3bef29f616794a4c8cb278/1770630412826/iav_contura_590t_style_global.pdf',
    '52T': 'https://www.contura.eu/download/18.df0648a1665f384bb9aad/1541670147544/iav_Contura_52T_se.pdf',
    '53': 'https://www.contura.eu/download/18.df0648a1665f384bb9aae/1541670157878/iav_Contura_53_se.pdf',
    '54': 'https://www.contura.eu/download/18.df0648a1665f384bb9aaf/1541670158042/iav_Contura_54_se.pdf',
    '54T': 'https://www.contura.eu/download/18.df0648a1665f384bb9ab0/1541670158097/iav_Contura_54T_se.pdf',
    '26K': 'https://www.contura.eu/download/18.df0648a1665f384bb9aa6/1541670048456/iav_Contura_26K_se.pdf',
    'i11': 'https://www.contura.eu/download/18.df0648a1665f384bb9b18/1541688083284/iav_Contura_i11_i21_se.pdf',
    'i21': 'https://www.contura.eu/download/18.df0648a1665f384bb9b18/1541688083284/iav_Contura_i11_i21_se.pdf',
    'i51': 'https://www.contura.eu/download/18.7dceffdb17b8178063c97e0/1644221436261/iav_Contura_i51_plat_sten_no.pdf',
    '580 Classic': 'https://www.contura.eu/download/18.df0648a1665f384bb9b10/1541687290945/iav_Contura_580_630_690_Classic_se.pdf',
    'Allmoge 520': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1a/1541687559432/iav_Contura_500-serien_se.pdf',
    'Allmoge 521': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1a/1541687559432/iav_Contura_500-serien_se.pdf',
    'Allmoge 523': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1a/1541687559432/iav_Contura_500-serien_se.pdf',
    'Allmoge 524': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1a/1541687559432/iav_Contura_500-serien_se.pdf',
    'Carina 522': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1a/1541687559432/iav_Contura_500-serien_se.pdf',
    'Sonya 503': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1a/1541687559432/iav_Contura_500-serien_se.pdf',
    'Duo 103': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1b/1541687559670/iav_Contura_200-serien_se.pdf',
    'Herrg\u00e5rd Classic 201': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1b/1541687559670/iav_Contura_200-serien_se.pdf',
    'Rustik 101': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1b/1541687559670/iav_Contura_200-serien_se.pdf',
    'Safir Classic 205': 'https://www.contura.eu/download/18.df0648a1665f384bb9b1b/1541687559670/iav_Contura_200-serien_se.pdf',
}


def hamta(url, dst):
    if os.path.exists(dst):
        return dst
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 StartKlart-session-391'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    if not data.startswith(b'%PDF'):
        raise RuntimeError('ej PDF')
    with open(dst, 'wb') as f:
        f.write(data)
    time.sleep(2.1)
    return dst


def main():
    for modell, url in MOD_URL.items():
        name = url.rsplit('/', 1)[-1]
        h = hashlib.sha256(url.encode()).hexdigest()[:16]
        dst = os.path.join(CACHE, h + '_' + name)
        try:
            hamta(url, dst)
            print('OK ', modell, name)
        except Exception as e:
            print('FEL', modell, name, e)


if __name__ == '__main__':
    main()
