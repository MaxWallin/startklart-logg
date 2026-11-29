'''Bygg fillistor.json ur sparade zipar for session 625.'''
import json
import os
import zipfile

HAR = os.path.dirname(os.path.abspath(__file__))


def _fil(namn):
    v = os.path.join(HAR, namn)
    if not os.path.exists(v):
        return None
    with zipfile.ZipFile(v) as zf:
        return sorted(zf.namelist())


fillistor = {
    'gamla_5': {
        '0115': _fil('paket_0115.zip'),
        '0117': _fil('paket_0117.zip'),
        '0160': _fil('paket_0160.zip'),
        '0162': _fil('paket_0162.zip'),
        '0188': _fil('paket_0188.zip'),
    },
    'nya_3': {
        '0163': _fil('paket_0163.zip'),
        '0123': _fil('paket_0123.zip'),
        '0186': _fil('paket_0186.zip'),
    },
    'ab': {'LAHALL_12_9_1_5m_fran_eldstaden': _fil('paket_ab.zip')},
    'ae': {'LAHALL_12_9_as_ab': _fil('paket_ae.zip')},
    'af': {
        '2321': {'zip_filer': _fil('paket_2321.zip')},
        '2380': {'zip_filer': _fil('paket_2380.zip')},
        '2580': {'zip_filer': _fil('paket_2580.zip')},
    },
    'ah_2321_under_nock': _fil('paket_ah_2321.zip'),
    'ai_tung_eldstad_konstruktionshandling': {
        '2580': {'med_kh': _fil('paket_ai_2580_med.zip')},
        '2321': {'med_kh': _fil('paket_ai_2321_med.zip')},
    },
    'aj_LAHALL_utan_prickar_0160': _fil('paket_aj.zip'),
}

with open(os.path.join(HAR, 'fillistor.json'), 'w', encoding='utf-8') as f:
    json.dump(fillistor, f, ensure_ascii=False, indent=2)
print('fillistor.json skriven')
