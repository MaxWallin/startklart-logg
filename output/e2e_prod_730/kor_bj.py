'''Session 730 BKM (bj): kundguiden en sida for alla 10 pilotkommuner.

Som output/e2e_prod_726b/kor_bj.py men for 0160, 0115, 0188, 0117, 0162,
0123, 0163, 0186, 2380, 2580. For varje:
- status 200
- fillistan ur zip:en sparas i fillistor.json
- kundguiden har sidantal 1
- innehaller "Fyll i sa har i e-tjansten", "Granska och klicka ",
  "Vikt pa eldstaden", "prestandadeklarationen"
- INTE "Granska och skicka in", INTE "DoP"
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
    sti = os.path.join(HAR, '..', '..', 'lokal_hemligt',
                       'pilotkod_e2e.txt')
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
}

_KODER = ['0160', '0115', '0188', '0117', '0162',
          '0123', '0163', '0186', '2380', '2580']


def _generate_kommun(cookie, kod):
    bet = _FASTIGHET[kod]
    trakt, block, enhet = _trakt_block_enhet(bet)
    px, py = _PLACEMENT[kod]
    boundary = '----StartKlart730Boundary'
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

    for kod in _KODER:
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
        utfall[kod] = {
            'kundguide_fil': namn,
            'sidor': sidor,
            'har_fyll_i': ('Fyll i s\u00e5 h\u00e4r i e-tj\u00e4nsten'
                           in text),
            'har_granska_klicka': 'Granska och klicka ' in text,
            'har_vikt_eldstad': 'Vikt p\u00e5 eldstaden' in text,
            'har_prestandadeklarationen': 'prestandadeklarationen' in text,
            'har_granska_skicka_in': 'Granska och skicka in' in text,
            'har_DoP': 'DoP' in text,
            'filer': filer,
        }
        print(json.dumps(utfall[kod], ensure_ascii=False, indent=2))

    with open(os.path.join(HAR, 'fillistor.json'), 'w') as f:
        json.dump(fillistor, f, indent=2, ensure_ascii=False)
    print('SKREV ' + os.path.join(HAR, 'fillistor.json'))

    med = os.path.join(HAR, 'bj_resultat.json')
    with open(med, 'w') as f:
        json.dump(utfall, f, indent=2, ensure_ascii=False)
    print('SKREV ' + med)

    ok = True
    for kod, info in utfall.items():
        if info.get('fel'):
            print('%s FEL: %s' % (kod, info['fel']))
            ok = False
            continue
        if info['sidor'] != 1:
            print('%s AVVIKELSE: sidor=%d' % (kod, info['sidor']))
            ok = False
        for n in ('har_fyll_i', 'har_granska_klicka', 'har_vikt_eldstad',
                  'har_prestandadeklarationen'):
            if not info[n]:
                print('%s saknar %s' % (kod, n))
                ok = False
        if info['har_granska_skicka_in']:
            print('%s AVVIKELSE: innehaller "Granska och skicka in"' % kod)
            ok = False
        if info['har_DoP']:
            print('%s AVVIKELSE: innehaller "DoP"' % kod)
            ok = False
    print('OK' if ok else 'NEJ (se ovan)')


if __name__ == '__main__':
    main()
