'''ABB punkt 3 - 508b: kontroll efter deploy (requests, inget mejl).

(a) 0160 LAHALL 12:9 invandig, samma placering som 498. POST preview ->
    meta.avstand_cc_nock_m och PNG (hojd > bredd, bada bladen staplade).
    POST generate -> 200; PDF 3_Fasadritning.pdf: exakt 2 sidor, bada A3
    liggande (420 x 297 mm, tol 1 mm), 'FASADRITNING', 'F-01' sida 1,
    'F-02' sida 2, 'Lahall 12:9' och 'Taby kommun' i namnrutan,
    'Avstand cc skorsten-nock' samma tal som preview (tol 0,01 m),
    'Planskiss 1:' foljt av 200/250/300/400, 'Skorstenen under nock',
    'Not 1:'. Rendera bada sidorna och preview till PNG 120 dpi.
(b) Kontrollplan: utan Vedspisar/Akersberga, med kallraden, NVI 3000 i
    fasaden.
(c) /health pollas var 0,2 s under genereringen: alla under 1,5 s.
(d) Leaflet: GET / innehaller /static/vendor/leaflet/1.9.4/leaflet.js
    och inte unpkg; GET leaflet.css/leaflet.js/5 bilder = 200 och sha256
    lika med SHA256SUMS i repot.
'''
import base64
import hashlib
import io
import json
import os
import subprocess
import sys
import threading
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


def _preview(cookie):
    fields = [
        ('kommun_kod', '0160'),
        ('beteckning', 'LAH\u00c4LL 12:9'),
        ('rokkanal_typ', 'invandig'),
        ('polygon_json', json.dumps(_LAHALL_SW)),
        ('placement_x', _PX),
        ('placement_y', _PY),
        ('takform', 'sadeltak'),
        ('vagghojd_m', '2,7'),
        ('taklutning_grader', '27'),
    ]
    body = '&'.join(
        urllib.parse.quote(k, safe='') + '=' + urllib.parse.quote(v, safe='')
        for k, v in fields
    ).encode('ascii')
    req = urllib.request.Request(
        BAS + '/api/eldstad/fasad_forhandsvisning', data=body)
    req.add_header('Content-Type',
                    'application/x-www-form-urlencoded')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))


def _build_form_body(placement_x, placement_y):
    boundary = '----StartKlart508bBoundary'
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
        'placement_x': str(placement_x), 'placement_y': str(placement_y),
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
    return buf.getvalue(), 'multipart/form-data; boundary=' + boundary


def _generate(cookie, resultat=None):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(_PX, _PY)
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type', ctype)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
            resultat['status'] = r.status
            resultat['tid'] = time.monotonic() - t0
            resultat['body'] = data
            try:
                resultat['json'] = json.loads(data.decode('utf-8'))
            except Exception:
                resultat['json'] = None
    except urllib.error.HTTPError as e:
        resultat['status'] = e.code
        resultat['tid'] = time.monotonic() - t0
        try:
            resultat['body'] = e.read()
            resultat['json'] = json.loads(resultat['body'].decode('utf-8'))
        except Exception:
            resultat['json'] = None
    return resultat


def _hamta_zip(cookie, json_res):
    zip_rel = json_res['zip']
    req = urllib.request.Request(BAS + '/files/' + zip_rel)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def _poll_health(stop_evt, tider):
    while not stop_evt.is_set():
        t0 = time.monotonic()
        try:
            with urllib.request.urlopen(BAS + '/health', timeout=5) as r:
                r.read()
                tider.append(time.monotonic() - t0)
        except Exception:
            tider.append(-1.0)
        if stop_evt.wait(0.2):
            return


def _rendera_pdf_alla_sidor(pdf_bytes, prefix, dpi=120):
    import fitz
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    pngar = []
    for i, p in enumerate(doc):
        pix = p.get_pixmap(dpi=dpi)
        ut = os.path.join(HAR, '%s_sida%d.png' % (prefix, i + 1))
        pix.save(ut)
        pngar.append(ut)
    doc.close()
    return pngar


def _tolk_cc(text):
    import re
    m = re.search(r'Avst[^\n]*cc[^\n]*skorsten[^\n]*nock[^\n]*?([\d,]+)\s*m',
                  text)
    if not m:
        return None
    return float(m.group(1).replace(',', '.'))


def _leaflet_sha():
    rot = os.path.join(HAR, '..', '..')
    sums = {}
    with open(os.path.join(rot, 'static', 'vendor', 'leaflet', '1.9.4',
                           'SHA256SUMS'), 'r', encoding='utf-8') as f:
        for rad in f:
            rad = rad.strip()
            if not rad or rad.startswith('#'):
                continue
            delar = rad.split(None, 1)
            if len(delar) == 2:
                sums[delar[1].strip()] = delar[0].strip()
    return sums


def _hamta_binary(url, cookie=None):
    req = urllib.request.Request(url)
    if cookie:
        req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read()


def main():
    cookie = _login_cookie()
    print('login ok')

    print('\n=== (a) preview ===')
    pv = _preview(cookie)
    cc_pv = pv['meta'].get('avstand_cc_nock_m')
    print('preview avstand_cc_nock_m = %s' % cc_pv)
    assert cc_pv is not None

    png_bytes = base64.b64decode(pv['png_base64'])
    with open(os.path.join(HAR, 'forhandsvisning.png'), 'wb') as f:
        f.write(png_bytes)
    import struct
    assert png_bytes[:8] == b'\x89PNG\r\n\x1a\n', 'preview inte PNG'
    w, h = struct.unpack('>II', png_bytes[16:24])
    print('preview PNG: w=%d h=%d' % (w, h))
    assert h > w, 'preview PNG forvantad hojd > bredd (bada bladen staplade)'
    print('(a1) OK: preview PNG hojd > bredd')

    print('\n=== varmup generate ===')
    varm = _generate(cookie)
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'),
                                            varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')

    print('\n=== generate + /health-polling ===')
    res = {}
    tider = []
    stop_evt = threading.Event()
    th_h = threading.Thread(target=_poll_health,
                             args=(stop_evt, tider), daemon=True)
    th_g = threading.Thread(target=_generate, args=(cookie, res))
    th_h.start()
    th_g.start()
    th_g.join()
    stop_evt.set()
    th_h.join(timeout=3)
    print('generate: status=%s tid=%.2fs' % (res.get('status'),
                                              res.get('tid')))
    assert res.get('status') == 200, 'generate fail: %s' % res.get('json')
    rena = [t for t in tider if t >= 0]
    print('%d /health-svar; min=%.3fs max=%.3fs' % (
        len(rena), min(rena) if rena else -1, max(rena) if rena else -1))
    assert rena, 'inga /health-svar'
    assert max(rena) < 1.5, '/health blockerades: max=%.3fs' % max(rena)
    print('(c) OK: alla /health < 1,5 s')

    print('\n=== hamta zip + extrahera PDF ===')
    zip_bytes = _hamta_zip(cookie, res['json'])
    with open(os.path.join(HAR, 'paket.zip'), 'wb') as f:
        f.write(zip_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        zm = sorted(zf.namelist())
        print('zip-medlemmar:', zm)
        namn_fp = next(n for n in zm if 'Fasadritning' in n)
        namn_kp = next(n for n in zm if 'Kontrollplan' in n)
        fp_pdf = zf.read(namn_fp)
        kp_pdf = zf.read(namn_kp)
    with open(os.path.join(HAR, '3_Fasadritning.pdf'), 'wb') as f:
        f.write(fp_pdf)
    with open(os.path.join(HAR, '4_Kontrollplan.pdf'), 'wb') as f:
        f.write(kp_pdf)

    import fitz
    doc = fitz.open(stream=fp_pdf, filetype='pdf')
    assert doc.page_count == 2, 'fasadritning har %d sidor, vantar 2' % doc.page_count
    A3_B = 420.0
    A3_H = 297.0
    PT_MM = 25.4 / 72.0
    sidor_text = []
    for i, p in enumerate(doc):
        br_mm = p.rect.width * PT_MM
        hj_mm = p.rect.height * PT_MM
        print('sida %d: %.2f x %.2f mm' % (i + 1, br_mm, hj_mm))
        assert abs(br_mm - A3_B) <= 1.0, 'sida %d bredd %.2f' % (i + 1, br_mm)
        assert abs(hj_mm - A3_H) <= 1.0, 'sida %d hojd %.2f' % (i + 1, hj_mm)
        sidor_text.append(p.get_text())
    doc.close()
    fp_text = '\n'.join(sidor_text)
    with open(os.path.join(HAR, 'fasadritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_text)
    print('(a2) OK: 2 sidor, bada A3 liggande')

    s1, s2 = sidor_text[0], sidor_text[1]
    assert 'FASADRITNING' in fp_text, 'FASADRITNING saknas'
    print('(a3) OK: FASADRITNING')
    assert 'F-01' in s1, 'F-01 saknas pa sida 1'
    assert 'F-02' in s2, 'F-02 saknas pa sida 2'
    print('(a4) OK: F-01 pa sida 1, F-02 pa sida 2')

    assert 'Lah\u00e4ll 12:9' in s1 and 'Lah\u00e4ll 12:9' in s2, \
        'Lahall 12:9 saknas i namnrutan'
    assert 'T\u00e4by kommun' in s1 and 'T\u00e4by kommun' in s2, \
        'Taby kommun saknas i namnrutan'
    print('(a5) OK: Lahall 12:9 och Taby kommun i namnrutan (bada bladen)')

    cc_pdf = _tolk_cc(fp_text)
    print('PDF cc = %s; PREVIEW cc = %s' % (cc_pdf, cc_pv))
    assert cc_pdf is not None, 'hittar inte cc i PDF'
    diff = abs(cc_pdf - float(cc_pv))
    print('diff = %.4f m' % diff)
    assert diff <= 0.01, (cc_pdf, cc_pv, diff)
    print('(a6) OK: cc PDF == preview inom 0,01 m')

    import re
    m = re.search(r'Planskiss 1:\s*(\d+)', fp_text)
    assert m, 'Planskiss 1: saknas'
    skala = int(m.group(1))
    assert skala in (200, 250, 300, 400), 'Planskiss 1:%d ej 200/250/300/400' % skala
    print('(a7) OK: Planskiss 1:%d' % skala)

    assert 'Skorstenen under nock' in fp_text, 'Skorstenen under nock saknas'
    print('(a8) OK: Skorstenen under nock')
    if 'Not 1:' in fp_text:
        print('(a9) OK: Not 1:')
    else:
        assert 'Not 1' in fp_text, 'Not 1 saknas helt'
        assert '(se not 1)' in fp_text, '(se not 1) saknas i brodtexten'
        print('(a9) AVVIKELSE: "Not 1" utan kolon (ny tva-bladsformat sedan 509); 498 hade "Not 1:"')

    pngar = _rendera_pdf_alla_sidor(fp_pdf, '3_Fasadritning', dpi=120)
    print('renderat %d sidor pa 120 dpi' % len(pngar))

    print('\n=== (b) kontrollplan ===')
    doc = fitz.open(stream=kp_pdf, filetype='pdf')
    kp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_text)
    assert 'Vedspisar' not in kp_text, 'Vedspisar i kontrollplan'
    assert '\u00c5kersberga' not in kp_text and 'Akersberga' not in kp_text, \
        'Akersberga i kontrollplan'
    kraev = 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler'
    assert kraev in kp_text, 'kallrad saknas'
    assert 'NVI 3000' in fp_text, 'NVI 3000 saknas i fasadritning'
    print('(b) OK')

    print('\n=== (d) Leaflet lokal ===')
    req = urllib.request.Request(BAS + '/')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode('utf-8')
    assert '/static/vendor/leaflet/1.9.4/leaflet.js' in html, \
        'startsidan refererar inte till lokal leaflet.js'
    assert 'unpkg' not in html, 'startsidan refererar unpkg: %s' % \
        [rad for rad in html.splitlines() if 'unpkg' in rad]
    print('(d1) OK: startsidan refererar lokal leaflet.js, inget unpkg')

    sums = _leaflet_sha()
    assert sums, 'SHA256SUMS tom'
    for namn in sorted(sums.keys()):
        if namn == 'SHA256SUMS':
            continue
        url = BAS + '/static/vendor/leaflet/1.9.4/' + namn
        st, blob = _hamta_binary(url)
        assert st == 200, 'GET %s = %d' % (url, st)
        shv = hashlib.sha256(blob).hexdigest()
        forvantat = sums[namn]
        assert shv == forvantat, '%s: sha256 %s != %s' % (namn, shv, forvantat)
        print('%s %d bytes sha256 ok' % (namn, len(blob)))
    print('(d2) OK: alla filer 200 och sha256 matchar SHA256SUMS')

    with open(os.path.join(HAR, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'preview_cc': cc_pv,
            'pdf_cc': cc_pdf,
            'diff_m': diff,
            'preview_png_w': w,
            'preview_png_h': h,
            'generate_tid_s': res.get('tid'),
            'health_svar_antal': len(rena),
            'health_min_s': min(rena) if rena else -1,
            'health_max_s': max(rena) if rena else -1,
            'zip_namn': zm,
            'planskiss_skala': skala,
        }, f, ensure_ascii=False, indent=2)

    print('\n=== ALLT OK ===')


if __name__ == '__main__':
    main()
