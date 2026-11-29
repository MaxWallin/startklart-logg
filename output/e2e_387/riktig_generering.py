# -*- coding: utf-8 -*-
'''Riktig generering mot lokal server for 510 Style i 0160 och i51 med 150.'''
import io
import urllib.request


def _post(form):
    boundary = '----StartKlart387'
    lines = []
    for k, v in form.items():
        lines.append('--' + boundary)
        lines.append('Content-Disposition: form-data; name="' + k + '"')
        lines.append('')
        lines.append(str(v))
    lines.append('--' + boundary + '--')
    body = '\r\n'.join(lines).encode('utf-8')
    req = urllib.request.Request(
        'http://localhost:8000/api/generate/eldstad',
        data=body,
        headers={'Content-Type': 'multipart/form-data; boundary=' + boundary},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def _hamta_pid(varumarke, modell, en=None):
    url = ('http://localhost:8000/api/produkter/eldstad/modeller?varumarke='
           + urllib.request.quote(varumarke))
    import json
    with urllib.request.urlopen(url, timeout=10) as r:
        mods = json.loads(r.read())['modeller']
    for m in mods:
        if m['visningsnamn'] == modell and (en is None or m['en_standard'] == en):
            return m['produkt_id']
    raise RuntimeError('ingen produkt: ' + varumarke + ' ' + modell)


def kor():
    pid_510 = _hamta_pid('Contura', '510 Style', 'EN 16510-2-1:2022')
    form_510 = {
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9',
        'tillverkare': 'Contura', 'modell': '510 Style',
        'produkt_id': pid_510,
        'placement_x': '10.0', 'placement_y': '10.0',
        'rokror_diameter_mm': '150',
        'rokkanal': 'invandig',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'antal_vaningar': '1', 'vaning': '1',
        'montor_firma': 'TestAB', 'montor_namn': 'T', 'montor_telefon': '070',
    }
    s, body = _post(form_510)
    print('510 Style 0160:', s, len(body))

    pid_i51 = _hamta_pid('Contura', 'i51', 'EN 16510-2-1:2022')
    form_i51 = dict(form_510)
    form_i51.update({'trakt': 'HACKSTA', 'block': '1', 'enhet': '14',
                     'modell': 'i51', 'produkt_id': pid_i51})
    s, body = _post(form_i51)
    print('i51 0160:', s, len(body))


if __name__ == '__main__':
    kor()
