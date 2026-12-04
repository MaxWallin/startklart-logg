'''Session 754 BNG (bj): kundguiden en sida for alla 17 pilotkommuner + 0114.

For varje pilot:
- status 200
- fillistan ur zip:en sparas i fillistor.json
- kundguiden har sidantal 1
- innehaller "Fyll i sa har i e-tjansten"
- innehaller profilens sista_knapp (eller generisk text om None)
- INTE "DoP", INTE "bekraftelse via e-post", INTE "Se prestandadeklarationen"
- 0183/0139/0187: "OBS: anmalan skickas direkt" finns

0114: /api/generate/eldstad svarar som for en ej-pilotkommun (ej 200).
'''
import io
import json
import os
import sys
import urllib.parse
import urllib.request
import urllib.error
import zipfile

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from tests._pdf_hjalp import GILTIG_PDF

NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'


def _las_kod():
    sti = os.path.join(HAR, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt')
    return open(sti).read().strip()


def _login_cookie():
    kod = _las_kod()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _trakt_block_enhet(bet):
    parts = bet.rsplit(None, 1)
    trakt = parts[0]
    be = parts[1] if len(parts) > 1 else '1:0'
    if ':' in be:
        block, enhet = be.split(':', 1)
    else:
        block, enhet = '', be
    return trakt, block, enhet


_PLACEMENT = {
    '0160': ('5.0', '5.0'),
    '0115': ('10.0', '10.0'),
    '0188': ('5.0', '5.0'),
    '0117': ('5.0', '5.0'),
    '0162': ('10.0', '10.0'),
    '0123': ('5.0', '5.0'),
    '0163': ('5.0', '5.0'),
    '0186': ('10.0', '10.0'),
    '2380': ('5.0', '5.0'),
    '2580': ('14.0', '15.0'),
    '2321': ('5.0', '5.0'),
    '0184': ('2.0', '2.0'),
    '0380': ('10.0', '10.0'),
    '0183': ('10.0', '10.0'),
    '0139': ('10.0', '10.0'),
    '0187': ('10.0', '10.0'),
    '0191': ('10.0', '10.0'),
    '0114': ('10.0', '10.0'),
}

_FASTIGHET = {
    '0160': 'LAH\u00c4LL 12:9',
    '0115': 'HACKSTA 1:14',
    '0188': 'MARUM 8:32',
    '0117': 'MARGRETELUND 13:4',
    '0162': 'MENJA 6',
    '0123': 'VIKSJ\u00d6 5:43',
    '0163': 'EREMITEN 20',
    '0186': 'J\u00c4RVEN 3',
    '2380': 'M\u00c5SEN 6',
    '2580': 'ERSN\u00c4S 18:22',
    '2321': 'LIEN 3:18',
    '0184': 'PR\u00c4STKRAGEN 2',
    '0380': 'STORVRETA 56:2',
    '0183': 'L\u00d6VS\u00c5NGAREN 6',
    '0139': 'FINNSTA 1:232',
    '0187': 'SKARP\u00d6 1:86',
    '0191': 'SJUDARG\u00c5RDEN 1:102',
    '0114': 'GRIMSTA 26:6',
}

_PILOT_KODER = ['0160', '0115', '0188', '0117', '0162',
                '0123', '0163', '0186', '2380', '2580', '2321',
                '0184', '0380', '0183', '0139', '0187', '0191']


def _las_profil(kod):
    sti = os.path.join(HAR, '..', '..', 'startklart', 'data',
                       'kommuner', kod + '.json')
    return json.load(open(sti))


def _generate_kommun(cookie, kod):
    bet = _FASTIGHET[kod]
    trakt, block, enhet = _trakt_block_enhet(bet)
    px, py = _PLACEMENT[kod]
    boundary = '----StartKlart754Boundary'
    buf = io.BytesIO()

    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)

    fields = {
        'kommun_kod': kod, 'trakt': trakt, 'block': block,
        'enhet': enhet, 'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin', 'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': px, 'placement_y': py,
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
        'sk_produkt_id': NVI3000_ID, 'skorsten_over_nock_m': '1,0',
    }
    for k, v in fields.items():
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        w(str(v) + '\r\n')
    w('--' + boundary + '\r\n')
    w('Content-Disposition: form-data; name="dop_eldstad"; '
      'filename="dop.pdf"\r\n')
    w('Content-Type: application/pdf\r\n\r\n')
    w(GILTIG_PDF)
    w('\r\n--' + boundary + '--\r\n')
    body = buf.getvalue()
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type',
                   'multipart/form-data; boundary=' + boundary)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
            return r.status, json.loads(data.decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')


def _hamta_zip(cookie, json_res):
    zip_rel = json_res['zip']
    req = urllib.request.Request(BAS + '/files/' + zip_rel)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def _pdf_sidor_och_text(pdf_bytes):
    import fitz
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    sidor = doc.page_count
    txt = ''
    for p in doc:
        txt += p.get_text()
    doc.close()
    return sidor, txt


def _kundguide_namn_och_pdf(zip_bytes):
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for namn in zf.namelist():
            if 'Kundguide' in namn or 'kundguide' in namn:
                return namn, zf.read(namn)
    return None, None


def main():
    cookie = _login_cookie()
    print('login ok')
    utfall = {}
    fillistor = {}

    for kod in _PILOT_KODER:
        print('\n=== (bj) generate %s ===' % kod)
        status, j = _generate_kommun(cookie, kod)
        print('generate %s: status=%s' % (kod, status))
        if status != 200:
            print('generate FEL: %s' % str(j)[:500])
            utfall[kod] = {'status': status, 'fel': str(j)[:500]}
            continue
        zb = _hamta_zip(cookie, j)
        with open(os.path.join(HAR, 'paket_%s.zip' % kod), 'wb') as f:
            f.write(zb)
        with zipfile.ZipFile(io.BytesIO(zb)) as zf:
            filer = zf.namelist()
        fillistor[kod] = filer
        print('filer: %s' % filer)
        namn, pdfb = _kundguide_namn_och_pdf(zb)
        if pdfb is None:
            print('ingen kundguide i zip:en for %s' % kod)
            utfall[kod] = {'status': 200, 'fel': 'ingen kundguide i zip'}
            continue
        with open(os.path.join(HAR, 'kundguide_%s.pdf' % kod), 'wb') as f:
            f.write(pdfb)
        sidor, text = _pdf_sidor_och_text(pdfb)
        with open(os.path.join(HAR, 'kundguide_%s.txt' % kod), 'w',
                  encoding='utf-8') as f:
            f.write(text)

        profil = _las_profil(kod)
        sista_knapp = (profil.get('eldstad', {}).get('etjanst_svar', {})
                       .get('sista_knapp'))
        utfall[kod] = {
            'kundguide_fil': namn,
            'sidor': sidor,
            'sista_knapp_profil': sista_knapp,
            'har_fyll_i': ('Fyll i s\u00e5 h\u00e4r i e-tj\u00e4nsten'
                           in text),
            'har_sista_knapp': (sista_knapp in text if sista_knapp
                                else ('Skicka' in text or '\u00d6ppna blanketten' in text)),
            'har_DoP': 'DoP' in text,
            'har_bekraftelse_mejl': ('bekr\u00e4ftelse via e-post'
                                     in text),
            'har_se_prestanda': 'Se prestandadeklarationen' in text,
            'har_obs_direkt': ('OBS: anm\u00e4lan skickas direkt'
                               in text),
            'filer': filer,
        }
        print(json.dumps(utfall[kod], ensure_ascii=False, indent=2))

    print('\n=== (bj) 0114 ej pilot ===')
    status, j = _generate_kommun(cookie, '0114')
    print('generate 0114: status=%s body=%s' % (status, str(j)[:200]))
    utfall['0114'] = {'status': status, 'body': str(j)[:200]}

    with open(os.path.join(HAR, 'fillistor.json'), 'w') as f:
        json.dump(fillistor, f, indent=2, ensure_ascii=False)
    print('SKREV ' + os.path.join(HAR, 'fillistor.json'))

    med = os.path.join(HAR, 'bj_resultat.json')
    with open(med, 'w') as f:
        json.dump(utfall, f, indent=2, ensure_ascii=False)
    print('SKREV ' + med)

    ok = True
    for kod in _PILOT_KODER:
        info = utfall[kod]
        if info.get('fel'):
            print('%s FEL: %s' % (kod, info['fel']))
            ok = False
            continue
        if info['sidor'] != 1:
            print('%s AVVIKELSE: sidor=%d' % (kod, info['sidor']))
            ok = False
        if not info['har_fyll_i'] and info['sista_knapp_profil']:
            print('%s saknar har_fyll_i' % kod)
            ok = False
        if not info['har_sista_knapp']:
            print('%s saknar sista_knapp=%r' % (kod, info['sista_knapp_profil']))
            ok = False
        if info['har_DoP']:
            print('%s innehaller "DoP"' % kod)
            ok = False
        if info['har_bekraftelse_mejl']:
            print('%s innehaller "bekraftelse via e-post"' % kod)
            ok = False
        if info['har_se_prestanda']:
            print('%s innehaller "Se prestandadeklarationen"' % kod)
            ok = False
        if kod in ('0183', '0139', '0187'):
            if not info['har_obs_direkt']:
                print('%s saknar "OBS: anmalan skickas direkt"' % kod)
                ok = False

    if utfall['0114']['status'] == 200:
        print('0114 AVVIKELSE: status=200 forvantade ej-pilot svar')
        ok = False
    else:
        print('0114 OK: status=%s (ej pilot)' % utfall['0114']['status'])

    print('OK' if ok else 'NEJ (se ovan)')


if __name__ == '__main__':
    main()
