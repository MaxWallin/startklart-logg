'''Session 518 ACM: produktion med requests efter namnbytet.

(f) GET /api/produkter/skorsten/modeller?varumarke=NVI -> exakt 'NVI 3000'
    och 'NVI 3000 Combi', bada has_dop=true.
(g) POST /api/generate/eldstad med sk_produkt_id = T450-id -> zip har
    *_Prestandadeklaration_skorsten.pdf med sha256 som borjar pa 106d6639
    och kundguide namner 'NVI 3000'.
'''
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
import zipfile

BAS = 'https://startklart.ai'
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

_PX = '10.34'
_PY = '1.71'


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


def _get_json(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def _build_form_body(sk_produkt_id):
    boundary = '----StartKlart518Boundary'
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
        'placement_x': _PX, 'placement_y': _PY,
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


def _generate(cookie, sk_produkt_id):
    body, ctype = _build_form_body(sk_produkt_id)
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type', ctype)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
            return r.status, time.monotonic() - t0, json.loads(data.decode('utf-8'))
    except urllib.error.HTTPError as e:
        body = e.read()
        return e.code, time.monotonic() - t0, json.loads(body.decode('utf-8'))


def _hamta_zip(cookie, zip_rel):
    req = urllib.request.Request(BAS + '/files/' + zip_rel)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    cookie = _login_cookie()
    print('login ok')

    print('\n=== (f) skorstenslistan via produktionen ===')
    mod_resp = _get_json(
        BAS + '/api/produkter/skorsten/modeller?varumarke=NVI', cookie)
    modeller = mod_resp.get('modeller', [])
    namnmap = {(m.get('visningsnamn') or m.get('modell')): m for m in modeller}
    print('NVI-modeller:', sorted(namnmap.keys()))
    nv3 = namnmap.get('NVI 3000')
    combi = namnmap.get('NVI 3000 Combi')
    assert nv3 is not None, 'NVI 3000 saknas: %s' % sorted(namnmap.keys())
    assert combi is not None, 'NVI 3000 Combi saknas: %s' % sorted(namnmap.keys())
    assert 'NVI 3000 T450' not in namnmap, 'Gamla T450-namnet kvar'
    assert 'NVI 3000 T450 Combi' not in namnmap, 'Gamla Combi-namnet kvar'
    assert nv3.get('has_dop') is True, 'NVI 3000 has_dop inte true: %s' % nv3
    assert combi.get('has_dop') is True, 'Combi has_dop inte true: %s' % combi
    print('(f) OK: NVI 3000 + NVI 3000 Combi med has_dop=true')
    nv3_id = nv3.get('produkt_id') or nv3.get('id')
    print('NVI 3000 id=%s' % nv3_id)

    print('\n=== (g) generate med sk_produkt_id = NVI 3000-id ===')
    status, tid, res_json = _generate(cookie, nv3_id)
    print('generate status=%s tid=%.2fs' % (status, tid))
    assert status == 200, 'generate fail: %s' % res_json
    zip_rel = res_json['zip']
    zip_bytes = _hamta_zip(cookie, zip_rel)
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_bytes)
    sk_pdf = None
    kg_pdf = None
    fp_pdf = None
    sk_namn = None
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        namn = sorted(zf.namelist())
        print('zip medlemmar:', namn)
        for n in namn:
            if 'Prestandadeklaration_skorsten' in n:
                sk_pdf = zf.read(n)
                sk_namn = n
            if n == 'kundguide.pdf':
                kg_pdf = zf.read(n)
            if 'Fasadritning' in n:
                fp_pdf = zf.read(n)
    assert sk_pdf is not None, '*_Prestandadeklaration_skorsten.pdf saknas'
    sha_zip = hashlib.sha256(sk_pdf).hexdigest()
    print('skorsten-DoP fil=%s sha256=%s bytes=%d' % (sk_namn, sha_zip, len(sk_pdf)))
    assert sha_zip.startswith('106d6639'), 'sha256 fel: %s' % sha_zip
    print('(g1) OK: sha256 borjar pa 106d6639')

    with open(os.path.join(HAR, 'Prestandadeklaration_skorsten.pdf'), 'wb') as f:
        f.write(sk_pdf)
    assert kg_pdf is not None, 'kundguide.pdf saknas'
    with open(os.path.join(HAR, 'kundguide.pdf'), 'wb') as f:
        f.write(kg_pdf)
    import fitz
    doc = fitz.open(stream=kg_pdf, filetype='pdf')
    kg_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kundguide_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kg_text)
    assert fp_pdf is not None, 'Fasadritning saknas i zip'
    doc = fitz.open(stream=fp_pdf, filetype='pdf')
    fp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_text)
    hela = kg_text + '\n' + fp_text
    assert re.search(r'\bNVI 3000\b', hela), \
        'NVI 3000 saknas i bade kundguide och fasadritning'
    assert 'NVI 3000 T450' not in hela, \
        'gamla T450-namnet finns kvar: kundguide eller fasadritning'
    print('(g2) OK: NVI 3000 syns i handlingen (ingen T450 kvar)')

    with open(os.path.join(HAR, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'nvi_modeller': sorted(namnmap.keys()),
            'nv3_id': nv3_id,
            'nv3_has_dop': nv3.get('has_dop'),
            'combi_has_dop': combi.get('has_dop'),
            'zip_rel': zip_rel,
            'zip_namn': namn,
            'skorsten_sha256': sha_zip,
            'generate_tid_s': tid,
        }, f, ensure_ascii=False, indent=2)
    print('\n=== ALLT OK ===')


if __name__ == '__main__':
    main()
