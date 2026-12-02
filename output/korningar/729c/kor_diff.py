'''Session 729c BKP: skriver diff_kompakt.md med vilka rader i
"Fyll i sa har i e-tjansten"-tabellen som skiljer mellan normal rendering
och 729b:s kompakta rendering, for alla 10 pilotkommuner. Anvander exakt
samma indata som output/korningar/729b/kor_lokalt.py.
'''
import io
import json
import os
import sys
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

from tests._pdf_hjalp import GILTIG_PDF  # noqa: F401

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

_SK_TOPP_M = 4.0
_NOCK_M = 4.92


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


def _generera_d(kod):
    '''Kor samma e2e som kor_lokalt.py men faangar d-dicten i
    generate_kundguide, utan att skriva PDF.'''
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

    fangst = {}

    from startklart.generators import kundguide as kg_mod
    orig_rita = kg_mod.rita_kundguide

    def _fang_rita(path, d, font_dir=None):
        if 'first' not in fangst:
            fangst['first'] = d
        else:
            fangst['second'] = d
        return orig_rita(path, d, font_dir=font_dir)

    with patch('%s.lm' % mod) as mock_lm, \
         patch('%s.fetch_ortofoto' % mod, return_value=(None, None, None)), \
         patch('%s.fetch_vagar' % mod, return_value=[]), \
         patch('startklart.config.KUNDFLODE', True), \
         patch('startklart.generators.fasadritning.rita_fasadritning',
               side_effect=_fake_rf), \
         patch.object(kg_mod, 'rita_kundguide', side_effect=_fang_rita), \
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
        r = client.post('/api/generate/eldstad', data=form, files=files)
    return r, fangst


def _hitta_fyll_tabell(d):
    for s in d.get('steg', []):
        rubrik = s.get('rubrik', '') if isinstance(s, dict) else ''
        if isinstance(s, dict) and rubrik.startswith('Fyll i'):
            return s.get('tabell') or None
    return None


def _esc_md(s):
    if s is None:
        return ''
    return str(s).replace('|', '\u2502')


def main():
    rapport = []
    for kod in _KODER:
        r, fangst = _generera_d(kod)
        if r.status_code != 200:
            rapport.append('## %s\n\nFEL HTTP %s\n' % (kod, r.status_code))
            continue
        normal = fangst.get('first') or {}
        kompakt = fangst.get('second')
        tab_n = _hitta_fyll_tabell(normal)
        tab_k = _hitta_fyll_tabell(kompakt) if kompakt else None
        rader_n = (tab_n or {}).get('rader') or []
        rader_k = (tab_k or {}).get('rader') or []
        rapport.append('## %s' % kod)
        rapport.append('')
        rapport.append('- Normal rendering: sidor=%d, tabellrader=%d' % (
            1 if not kompakt else 2, len(rader_n)))
        if kompakt:
            rapport.append('- Kompakt rendering: tabellrader=%d' % len(rader_k))
        else:
            rapport.append('- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)')
        rapport.append('')
        rapport.append('### Tabellens rader')
        rapport.append('')
        rapport.append('| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |')
        rapport.append('|---|----|----|----|----|----|')
        kompakt_etiketter = [r[0] for r in rader_k] if tab_k else None
        n = max(len(rader_n), len(rader_k) if tab_k else 0)
        for i in range(n):
            n_et = rader_n[i][0] if i < len(rader_n) else ''
            n_va = rader_n[i][1] if i < len(rader_n) else ''
            if tab_k:
                k_et = rader_k[i][0] if i < len(rader_k) else ''
                k_va = rader_k[i][1] if i < len(rader_k) else ''
            else:
                k_et = n_et
                k_va = n_va
            status = 'IDENTISK' if (n_et == k_et and n_va == k_va) else 'SKILLNAD'
            if tab_k and ('byggstart' in (n_et or '').lower()
                           and not any('byggstart' in (ke or '').lower()
                                        for ke in kompakt_etiketter)):
                status = 'FLYTTAD UT UR TABELL'
            rapport.append('| %d | %s | %s | %s | %s | %s |' % (
                i + 1,
                _esc_md(n_et), _esc_md(k_et),
                _esc_md(n_va), _esc_md(k_va), status))
        rapport.append('')
        if kompakt:
            noter_n = normal.get('noter') or []
            noter_k = kompakt.get('noter') or []
            andr_noter = [i for i in range(min(len(noter_n), len(noter_k)))
                           if noter_n[i] != noter_k[i]]
            lagg = max(0, len(noter_k) - len(noter_n))
            rapport.append('### Ovriga kompaktpass-andringar')
            rapport.append('')
            rapport.append('- Noter: %d normalt, %d kompakt (indexer med skillnad: %s; '
                          'tillagda rader: %d — byggstart hamnar har)' % (
                len(noter_n), len(noter_k), andr_noter or 'inga', lagg))
            steg_n = normal.get('steg') or []
            steg_k = kompakt.get('steg') or []
            text_andr = []
            for i in range(min(len(steg_n), len(steg_k))):
                tn = steg_n[i].get('text') if isinstance(steg_n[i], dict) else None
                tk = steg_k[i].get('text') if isinstance(steg_k[i], dict) else None
                if tn != tk:
                    text_andr.append('steg %d (%s)' % (
                        i + 1,
                        (steg_n[i].get('rubrik') or '')[:40]))
            rapport.append('- Stegtexter andrade: %s' % (
                ', '.join(text_andr) if text_andr else 'inga'))
            efter_n = normal.get('efter_startbesked') or []
            efter_k = kompakt.get('efter_startbesked') or []
            efter_andr = [i for i in range(min(len(efter_n), len(efter_k)))
                           if efter_n[i] != efter_k[i]]
            rapport.append('- efter_startbesked andrade: %s' % (
                efter_andr if efter_andr else 'inga'))
            tn = 'tidslinje' in normal
            tk = 'tidslinje' in kompakt
            rapport.append('- Tidslinje: normal=%s, kompakt=%s' % (tn, tk))
            rapport.append('')
    out_md = os.path.join(HAR, 'diff_kompakt.md')
    with open(out_md, 'w', encoding='utf-8') as f:
        f.write('# Diff normal vs kompakt rendering (BKP 729c)\n\n')
        f.write('Indata: output/korningar/729b/kor_lokalt.py (sk_topp 4.0 m, '
                'nockhojd 4.92 m, samma for alla 10).\n\n')
        f.write('\n'.join(rapport))
    print('SKREV ' + out_md)


if __name__ == '__main__':
    main()
