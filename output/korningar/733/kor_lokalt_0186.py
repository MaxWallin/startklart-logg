'''Session 733 BKZ: genererar kundguide + paket lokalt for 0186 Lidingo
med utanpaliggande respektive invandig ny skorsten. Skriver guide-text
och zip-innehall till output/korningar/733/. Ingen natverk, ingen deploy.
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


def _form(rokkanal_typ):
    return {
        'kommun_kod': '0186',
        'trakt': 'JARVEN', 'block': '', 'enhet': '3',
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin', 'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': rokkanal_typ, 'rokkanal_position': '0.5',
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


_SK_TOPP_M = 4.0
_NOCK_M = 4.92


def _generera(rokkanal_typ):
    pdf = _gor_pdf()
    form = _form(rokkanal_typ)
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
            'geometry': geom, 'kommun_kod': '0186', 'kommunnamn': '',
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


def _las_pdf_text(path):
    doc = fitz.open(path)
    txt = ''
    for p in doc:
        txt += p.get_text()
    doc.close()
    return txt


def main():
    from startklart.config import OUTPUT_DIR
    rapport = {}
    for rokkanal_typ in ('utanpaliggande', 'invandig'):
        r = _generera(rokkanal_typ)
        print('=== %s HTTP %s ===' % (rokkanal_typ, r.status_code))
        if r.status_code != 200:
            print(r.text[:500])
            continue
        j = r.json()
        kg_rel = j.get('kundguide')
        zip_rel = j.get('zip')
        kg_path = os.path.join(OUTPUT_DIR, kg_rel)
        zip_path = os.path.join(OUTPUT_DIR, zip_rel)
        txt = _las_pdf_text(kg_path)
        out_txt = os.path.join(HAR, 'kundguide_0186_%s.txt' % rokkanal_typ)
        with open(out_txt, 'w', encoding='utf-8') as f:
            f.write(txt)
        with zipfile.ZipFile(zip_path) as zf:
            filer = zf.namelist()
        rapport[rokkanal_typ] = {
            'kundguide_txt': out_txt,
            'zip_namelist': filer,
            'fasad_paverkas_rad_har_ja': 'P\u00e5verkas fasad' in txt and 'Ja' in txt,
            'har_anmalan_rubrik': 'Anm\u00e4lan om eldstad' in txt,
            'har_bygglov': 'bygglov' in txt.lower(),
            'etjanst_url': j.get('etjanst_url'),
            'etjanst_rubrik': (j.get('etjanst') or {}).get('rubrik'),
        }
        print('kundguide -> %s' % out_txt)
        print('zip filer: %s' % ', '.join(filer))
    out_rapport = os.path.join(HAR, 'rapport_bkz.json')
    with open(out_rapport, 'w', encoding='utf-8') as f:
        json.dump(rapport, f, indent=2, ensure_ascii=False)
    print('SKREV ' + out_rapport)


if __name__ == '__main__':
    main()
