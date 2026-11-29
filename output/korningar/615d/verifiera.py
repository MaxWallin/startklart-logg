# -*- coding: utf-8 -*-
'''Verifiera att PDF:er i output/utskick_2026-11-23/lahall/ visar 'Lah\u00e4ll 12:9'
och aldrig 'Lahall' (ASCII). Prestandadeklarationerna ar tillverkarnas DoP:er
som saknar fastighetsbeteckning, de verifieras bara att de inte innehaller 'Lahall'.'''
import glob
import os
import sys

from pypdf import PdfReader

OUT = '/Users/max/StartKlart/output/utskick_2026-11-23/lahall'

NAMN_MED = 'Lah\u00e4ll 12:9'
NAMN_UTAN = 'Lahall'

EXTERNA = {'4_Prestandadeklaration_eldstad.pdf',
           '5_Prestandadeklaration_skorsten.pdf'}

pdfs = sorted(glob.glob(os.path.join(OUT, '*.pdf')))
ok = True
for p in pdfs:
    namn = os.path.basename(p)
    r = PdfReader(p)
    txt = ''
    for sida in r.pages:
        txt += sida.extract_text() or ''
    har_med = NAMN_MED in txt
    har_utan = NAMN_UTAN in txt
    if namn in EXTERNA:
        status_med = 'N/A'
    else:
        status_med = 'OK' if har_med else 'FEL'
        if not har_med:
            ok = False
    status_utan = 'OK' if not har_utan else 'FEL'
    if har_utan:
        ok = False
    print('%s  Lah\u00e4ll=%s  utan-\u00e4=%s  (sida=%d)' % (
        namn, status_med, status_utan, len(r.pages)))
    if 'Fasadritning' in namn:
        bfs = 'BFS 2024:7' in txt
        nvi = 'NVI 3000' in txt
        print('  fasad: BFS 2024:7=%s  NVI 3000=%s' % (bfs, nvi))
        if not bfs or nvi:
            ok = False

print('TOTALT: %s' % ('OK' if ok else 'FEL'))
sys.exit(0 if ok else 1)
