'''Session 538: kallar lokal server (KUNDFLODE=1) /api/generate/eldstad
for Taby LAHALL 12:9 och verifierar att bade plan och fasad
innehaller 'Täby kommun' i namnrutan.'''
import io
import json
import os
import sys
import urllib.request

import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas as _c

URL = 'http://localhost:8000'


def _bygg_minimal_pdf():
    buf = io.BytesIO()
    c = _c.Canvas(buf, pagesize=A4)
    c.drawString(100, 700, 'test')
    c.save()
    return buf.getvalue()


def _poll_run(run_id, max_sek=60):
    import time
    url = URL + '/api/run/' + run_id
    for _ in range(max_sek):
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                b = json.loads(r.read())
                if b.get('klar'):
                    return b
        except Exception as e:
            print('poll err', e)
        time.sleep(1)
    return None


def main():
    import requests
    form = {
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL',
        'block': '12', 'enhet': '9',
        'in_detaljplan': 'true',
        'tillverkare': 'Contura', 'modell': '510 Style',
        'effekt_kw': '6.0', 'rokgas_temp_c': '220',
        'verkningsgrad': '0.80', 'vikt_kg': '120.0',
        'rokror_diameter_mm': '150',
        'rokkanal_typ': 'invandig',
        'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Testsson',
        'montor_telefon': '0701234567',
        'tilluftsintag_grannhus': 'Nej',
        'placement_x': '5.3', 'placement_y': '6.85',
        'takform': 'sadeltak', 'vagghojd_m': '2,7',
        'taklutning_grader': '27',
    }
    files = {'dop_eldstad': ('dop.pdf', _bygg_minimal_pdf(),
                              'application/pdf')}
    resp = requests.post(URL + '/api/generate/eldstad', data=form,
                         files=files, timeout=120)
    print('status', resp.status_code)
    if resp.status_code != 200:
        print(resp.text[:800])
        sys.exit(1)
    body = resp.json()
    print('body keys:', list(body)[:10])
    run_id = body.get('run_id')
    print('run_id', run_id)
    print('files:', body.get('files') or body.get('bilagor') or '(?)')
    out_dir = os.path.join('/Users/max/StartKlart/output', run_id)
    plan = os.path.join(out_dir, 'planritning_inomhus.pdf')
    fasad = os.path.join(out_dir, 'fasadritning_1.pdf')
    for fp in (plan, fasad):
        if not os.path.exists(fp):
            print('SAKNAS', fp)
            continue
        doc = pymupdf.open(fp)
        txt = ''.join(pg.get_text() for pg in doc)
        doc.close()
        taby = txt.count('T\u00e4by kommun')
        sto = txt.count('Stockholm')
        print('%s: taby=%d stockholm=%d' % (
            os.path.basename(fp), taby, sto))


if __name__ == '__main__':
    main()
