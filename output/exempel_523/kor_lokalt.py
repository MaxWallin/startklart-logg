'''Lokalt (http://127.0.0.1:8000) genererar paket for Lahall 12:9 med en
placering dar tva narmaste vaggar ligger 0,6-1,0 m fran eldstaden och
brandavstandscirkeln inte korsar nagon vagg. Sparar 2_Planritning.pdf och
en 150 dpi PNG under output/exempel_523/. Pilotkod lases fran filen, aldrig
utskriven.'''
import base64
import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
import zipfile

BAS = 'http://127.0.0.1:8000'
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from tests._pdf_hjalp import GILTIG_PDF

_LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]

NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'


def _login_cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                             'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _build_form_body(sk_produkt_id, px, py):
    boundary = '----StartKlart523Boundary'
    buf = io.BytesIO()

    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)

    fields = {
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12',
        'enhet': '9', 'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': '%.2f' % px, 'placement_y': '%.2f' % py,
        'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
        'typ': 'braskamin', 'effekt_kw': '7.0',
        'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
        'verkningsgrad': '82', 'vikt_kg': '150',
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin',
        'takform': 'sadeltak', 'vagghojd_m': '2,7',
        'taklutning_grader': '27',
        'innervagg_finns': 'nej',
        'sk_produkt_id': sk_produkt_id,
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
    w('\r\n')
    w('--' + boundary + '--\r\n')
    return buf.getvalue(), 'multipart/form-data; boundary=' + boundary


def _generate(cookie, px, py):
    body, ctype = _build_form_body(NVI3000_ID, px, py)
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type', ctype)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
            return {
                'status': r.status,
                'tid': time.monotonic() - t0,
                'json': json.loads(data.decode('utf-8')),
            }
    except urllib.error.HTTPError as e:
        try:
            bd = e.read().decode('utf-8')
        except Exception:
            bd = ''
        print('HTTP %s: %s' % (e.code, bd[:500]))
        raise


def _hamta_zip(cookie, json_res):
    zip_rel = json_res['zip']
    req = urllib.request.Request(BAS + '/files/' + zip_rel)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    px = float(os.environ.get('PX', '1.4'))
    py = float(os.environ.get('PY', '10.0'))
    print('placement_x=%.2f placement_y=%.2f' % (px, py))

    cookie = _login_cookie()
    print('login ok')

    res = _generate(cookie, px, py)
    print('generate: status=%s tid=%.2fs zip=%s' % (
        res['status'], res['tid'], res['json'].get('zip')))

    zip_bytes = _hamta_zip(cookie, res['json'])
    zip_path = os.path.join(HAR, 'paket.zip')
    with open(zip_path, 'wb') as f:
        f.write(zip_bytes)
    print('skrev', zip_path, len(zip_bytes), 'bytes')

    pdf_bytes = None
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        namn = sorted(zf.namelist())
        print('zip-medlemmar:', namn)
        for n in namn:
            if 'Planritning' in n:
                pdf_bytes = zf.read(n)
                break
    assert pdf_bytes, '2_Planritning.pdf saknas i zip'

    pdf_path = os.path.join(HAR, 'Planritning_exempel_Lahall_12_9.pdf')
    with open(pdf_path, 'wb') as f:
        f.write(pdf_bytes)
    print('skrev', pdf_path, len(pdf_bytes), 'bytes')

    import pymupdf
    d = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    txt_all = []
    for i, p in enumerate(d):
        txt = p.get_text()
        txt_all.append(txt)
        print('--- sida %d (%s) ---' % (i + 1, p.rect))
        for line in txt.split('\n'):
            if line.strip():
                print(repr(line))
        pix = p.get_pixmap(dpi=150)
        png_path = os.path.join(HAR,
            'Planritning_exempel_Lahall_12_9_sida%d.png' % (i + 1))
        pix.save(png_path)
        print('rend 150 dpi:', png_path)
    d.close()
    with open(os.path.join(HAR, 'planritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write('\n'.join(txt_all))


if __name__ == '__main__':
    main()
