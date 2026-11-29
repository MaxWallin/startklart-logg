'''Session 356: anropar /api/generate/eldstad direkt mot localhost
med nya innervagg_* falten for 0160 LAHALL 12:9 (Nej) och
0188 MARUM 8:32 (Ja + Framfor + Vanster + brannbar Ja).'''
import io
import os
import zipfile

import pymupdf
import requests

_BAS = 'http://localhost:8000'
_UT = os.path.dirname(os.path.abspath(__file__))


_CONTURA_I8 = '54a0db16-be2f-4c88-b88f-0d122c5ded0d'


def _bygg_formdata(kommun, trakt, block, enhet, innervagg):
    fd = {
        'kommun_kod': kommun, 'kommun': 'placeholder',
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'K\u00f6k', 'rum_overvaning': '',
        'produkt_id': _CONTURA_I8,
        'tillverkare': 'Contura', 'modell': 'i8', 'typ': 'braskamin',
        'rokkanal_typ': 'invandig', 'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Kontakt',
        'montor_telefon': '070-000 00 00',
        'montor_epost': 'info@startklart.ai',
        'rokror_diameter_mm': '150',
        'innervagg_finns': innervagg.get('innervagg_finns', 'nej'),
        'innervagg_sidor': ','.join(innervagg.get('sidor') or []),
        'innervagg_brannbar': innervagg.get('brannbar', ''),
        'placement_x': '5.0',
        'placement_y': '5.0',
        'eld_riktning_grad': '270',
    }
    return fd


def _hamta_zip(zip_href):
    r = requests.get(_BAS + '/files/' + zip_href, timeout=180)
    r.raise_for_status()
    return r.content


def _planritning_text(zip_bytes):
    zf = zipfile.ZipFile(io.BytesIO(zip_bytes))
    for n in zf.namelist():
        if 'planritning' in n.lower() and n.endswith('.pdf'):
            data = zf.read(n)
            doc = pymupdf.open(stream=data, filetype='pdf')
            s = ''
            for pg in doc:
                s += pg.get_text()
            return s, n
    return '', ''


def kor(kommun, trakt, block, enhet, innervagg, utnamn):
    print('== %s %s %s:%s ==' % (kommun, trakt, block, enhet))
    fd = _bygg_formdata(kommun, trakt, block, enhet, innervagg)
    r = requests.post(_BAS + '/api/generate/eldstad', data=fd, timeout=300)
    print('status', r.status_code)
    if r.status_code != 200:
        print('BODY', r.text[:800])
        raise SystemExit('fel i %s' % kommun)
    j = r.json()
    zip_href = j.get('zip') or j.get('zip_href')
    files = j.get('files') or []
    print('run_id', j.get('run_id'))
    print('zip_href', zip_href)
    print('files', len(files))
    assert len(files) >= 1, j
    zb = _hamta_zip(zip_href)
    ut = os.path.join(_UT, utnamn)
    with open(ut + '.zip', 'wb') as fh:
        fh.write(zb)
    txt, filn = _planritning_text(zb)
    print('planritning fil', filn, 'tecken', len(txt))
    if innervagg.get('innervagg_finns') == 'ja':
        assert 'Innerv\u00e4gg inom 1 m' in txt, txt[:400]
        for s in innervagg.get('sidor') or []:
            name = {'framfor': 'framf\u00f6r', 'vanster': 'v\u00e4nster',
                     'hoger': 'h\u00f6ger', 'bakom': 'bakom'}[s]
            assert name in txt, (s, txt[:400])
        if innervagg.get('brannbar') == 'ja':
            assert 'br\u00e4nnbar' in txt, txt[:400]
    else:
        assert 'Ingen innerv\u00e4gg inom 1 m' in txt, txt[:400]
    with open(ut + '_planritning.txt', 'w', encoding='utf-8') as fh:
        fh.write(txt)
    print('OK')


if __name__ == '__main__':
    kor('0160', 'LAH\u00c4LL', '12', '9',
        {'innervagg_finns': 'nej', 'sidor': [], 'brannbar': ''},
        '0160_nej')
    kor('0188', 'MARUM', '8', '32',
        {'innervagg_finns': 'ja',
         'sidor': ['framfor', 'vanster'], 'brannbar': 'ja'},
        '0188_ja')
    print('KLART')
