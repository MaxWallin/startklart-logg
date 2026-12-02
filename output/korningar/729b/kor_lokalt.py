'''Session 729b BKH/BKI: genererar kundguide lokalt for alla 10 pilotkommuner
med SAMMA indata for alla 10 (motsvarande produktionens e2e i
output/e2e_prod_726b/kor_bj.py). Form-falten ar identiska med kor_bj.py
och mockad skorstengeometri ar sk_topp=4.0 m (UNDER nock=4.92 m) for ALLA
10 kommuner, vilket replikerar vad produktionen fick for 0186 och 2380
(real fasad gav under_nock) och ar varsta fallet; da tillkommer "mynningen
over nock"-noten for alla och skorsten_kommuntext for de kommuner som har
en (2380, 2580). Rapporterar sidantal per kommun och langder.
'''
import io
import json
import os
import sys
import zipfile
from unittest.mock import patch

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..', '..'))
sys.path.insert(0, ROT)

os.environ['KUNDFLODE'] = '1'
os.environ.setdefault('LM_CLIENT_ID', 'dummy')
os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
os.environ.setdefault('STORAGE_BACKEND', 'local')

import fitz
from fastapi import FastAPI
from fastapi.testclient import TestClient
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas as _c
from shapely.geometry import Polygon

from tests._pdf_hjalp import GILTIG_PDF

_KODER = ['0160', '0115', '0188', '0117', '0162', '0123',
          '0163', '0186', '2380', '2580']

_FASTIGHET = {
    '0160': ('TABY', '1', '1'),
    '0115': ('VALLENTUNA', '2', '1'),
    '0188': ('NORRTALJE', '1', '1'),
    '0117': ('OSTERAKER', '1', '1'),
    '0162': ('MENJA', '', '6'),
    '0123': ('BOTKYRKA', '1', '1'),
    '0163': ('SOLLENTUNA', '1', '1'),
    '0186': ('JARVEN', '', '3'),
    '2380': ('MASEN', '', '6'),
    '2580': ('LULEA', '1', '1'),
}


def _gor_pdf():
    buf = io.BytesIO()
    c = _c.Canvas(buf, pagesize=A4)
    c.drawString(100, 700, 'test')
    c.save()
    return buf.getvalue()


def _app():
    from startklart.routes.eldstad import router, _etjanst_mapp_cache
    _etjanst_mapp_cache.clear()
    app = FastAPI()
    app.include_router(router)
    return app


def _form(kod):
    trakt, block, enhet = _FASTIGHET[kod]
    return {
        'kommun_kod': kod,
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin', 'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': '5.0', 'placement_y': '5.0',
        'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
        'typ': 'braskamin', 'effekt_kw': '7.0',
        'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
        'verkningsgrad': '82', 'vikt_kg': '150',
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin', 'takform': 'sadeltak',
        'vagghojd_m': '2,7', 'taklutning_grader': '27',
        'nockhojd_m': '4,92', 'skorsten_bredd_m': '0,25',
        'sk_tillverkare': 'Naldens Varmeindustri AB',
        'sk_modell': 'NVI 3000',
        'skorsten_over_nock_m': '1,0',
    }


# SAMMA for alla 10 kommuner: sk_topp UNDER nock (4.0 < 4.92).
# Detta var det produktionen fick for 0186 och 2380 via riktig fasad-
# berakning, och det ar varsta fallet (triggar "mynningen over nock"-
# noten + skorsten_kommuntext for 2380/2580).
_SK_TOPP_M = 4.0
_NOCK_M = 4.92


def _generera(kod):
    pdf = _gor_pdf()
    form = _form(kod)
    files = [
        ('dop_eldstad', ('dop.pdf', pdf, 'application/pdf')),
        ('dop_skorsten', ('dop_sk.pdf', pdf, 'application/pdf')),
    ]
    mod = 'startklart.routes.eldstad'
    geom = Polygon([(6600000.0, 1700000.0), (6600100.0, 1700000.0),
                    (6600100.0, 1700100.0), (6600000.0, 1700100.0)])

    def _fake_rf(_d):
        return (
            pdf,
            None,
            {
                'skorsten_topp_m': _SK_TOPP_M,
                'nockhojd_m': _NOCK_M,
                'uppfyllt': True,
                'nvi_min_over_taktackning_m': None,
                'form_varning': False,
            },
        )

    with patch('%s.lm' % mod) as mock_lm, \
         patch('%s.fetch_ortofoto' % mod, return_value=(None, None, None)), \
         patch('%s.fetch_vagar' % mod, return_value=[]), \
         patch('startklart.generators.fasadritning.rita_fasadritning',
               side_effect=_fake_rf), \
         TestClient(_app(), raise_server_exceptions=False) as client:
        mock_lm.download_fastighetsindelning.return_value = '/tmp/fi'
        mock_lm.find_fastighet_by_beteckning.return_value = {
            'bounds': (6600000.0, 1700000.0, 6600100.0, 1700100.0),
            'geometry': geom, 'kommun_kod': kod, 'kommunnamn': '',
        }
        mock_lm.download_byggnader.return_value = '/tmp/bygg'
        bygg_geom = Polygon([(6600040.0, 1700040.0), (6600060.0, 1700040.0),
                             (6600060.0, 1700060.0), (6600040.0, 1700060.0)])
        mock_lm.find_byggnader_near.return_value = []
        mock_lm.find_byggnader_within.return_value = [{
            'geometry': bygg_geom, 'andamal': 'Bostad; Enbostadshus',
        }]
        mock_lm.find_granspunkter.return_value = []
        return client.post('/api/generate/eldstad', data=form, files=files)


def _sidor_och_text(pdf_bytes):
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    sidor = doc.page_count
    txt = ''
    for p in doc:
        txt += p.get_text()
    doc.close()
    return sidor, txt


def main():
    rapport = {}
    for kod in _KODER:
        r = _generera(kod)
        if r.status_code != 200:
            print('%s: HTTP %s' % (kod, r.status_code))
            print(r.text[:500])
            rapport[kod] = {'status': r.status_code,
                             'fel': r.text[:500]}
            continue
        j = r.json()
        kg_rel = j.get('kundguide')
        if not kg_rel:
            rapport[kod] = {'status': 200, 'fel': 'ingen kundguide'}
            continue
        from startklart.config import OUTPUT_DIR
        kg_path = os.path.join(OUTPUT_DIR, kg_rel)
        with open(kg_path, 'rb') as f:
            pdfb = f.read()
        sidor, text = _sidor_och_text(pdfb)
        with open(os.path.join(HAR, 'kundguide_%s.txt' % kod), 'w',
                  encoding='utf-8') as f:
            f.write(text)
        info = {
            'sidor': sidor,
            'tecken': len(text),
            'rader_fyll_i': 0,
        }
        rad = []
        samla = False
        for line in text.splitlines():
            if line.startswith('Fyll i s\u00e5 h\u00e4r'):
                samla = True
                continue
            if samla:
                if line.startswith('Ladda upp') or line.startswith('S\u00f6kanderoll'):
                    break
                if line.strip():
                    rad.append(line)
        info['rader_fyll_i'] = len(rad)
        info['warnings'] = len(j.get('warnings') or [])
        info['har_fyll_i'] = ('Fyll i s\u00e5 h\u00e4r i e-tj\u00e4nsten'
                              in text)
        rapport[kod] = info
        print('%s sidor=%d tecken=%d rader_fyll_i=%d warn=%d' % (
            kod, sidor, len(text), len(rad), info['warnings']))
    with open(os.path.join(HAR, 'rapport_bkh.json'), 'w') as f:
        json.dump(rapport, f, indent=2, ensure_ascii=False)
    print('SKREV ' + os.path.join(HAR, 'rapport_bkh.json'))


if __name__ == '__main__':
    main()
