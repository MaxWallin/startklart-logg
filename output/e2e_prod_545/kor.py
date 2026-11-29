'''AGR - 545: kontroll efter deploy (requests, inget mejl).

Bygger pa 524 kor.py med (a)-(d), anpassad for 545 (e)-(j).
'''
import base64
import hashlib
import io
import json
import os
import re
import struct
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

NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'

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


def _preview(cookie, extra=None):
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
    if extra:
        fields = [(k, v) for k, v in fields if k not in dict(extra)]
        fields += list(extra)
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


def _build_form_body(placement_x, placement_y, sk_produkt_id=None,
                      rokkanal_typ='invandig', extra=None):
    boundary = '----StartKlart545Boundary'
    buf = io.BytesIO()

    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)

    fields = {
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12',
        'enhet': '9', 'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': rokkanal_typ, 'rokkanal_position': '0.5',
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
    if sk_produkt_id:
        fields['sk_produkt_id'] = sk_produkt_id
    if extra:
        fields.update(extra)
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


def _generate(cookie, resultat=None, sk_produkt_id=None,
                rokkanal_typ='invandig', extra=None):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(_PX, _PY, sk_produkt_id=sk_produkt_id,
                                      rokkanal_typ=rokkanal_typ, extra=extra)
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
    m = re.search(r'Avst[^\n]*cc[^\n]*skorsten[^\n]*nock[^\n]*?([\d,]+)\s*m',
                  text)
    if not m:
        return None
    return float(m.group(1).replace(',', '.'))


def _get(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()


def _post_json(url, data, cookie):
    body = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(url, data=body)
    req.add_header('Content-Type', 'application/json')
    req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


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
    assert png_bytes[:8] == b'\x89PNG\r\n\x1a\n', 'preview inte PNG'
    w, h = struct.unpack('>II', png_bytes[16:24])
    print('preview PNG: w=%d h=%d' % (w, h))
    assert h > w, 'preview PNG: forvantad hojd > bredd'
    print('(a1) OK: preview PNG hojd > bredd')

    print('\n=== varmup generate ===')
    varm = _generate(cookie)
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'),
                                            varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')

    print('\n=== generate (a) + /health-polling (c) ===')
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
    assert 'F-01' in s1 and 'F-02' in s2, 'F-01/F-02 saknas'
    assert 'Lah\u00e4ll 12:9' in s1, 'Lahall 12:9 saknas'
    assert 'T\u00e4by kommun' in s1, 'Taby kommun saknas'
    cc_pdf = _tolk_cc(fp_text)
    print('PDF cc = %s; PREVIEW cc = %s' % (cc_pdf, cc_pv))
    diff = abs(cc_pdf - float(cc_pv))
    assert diff <= 0.01, (cc_pdf, cc_pv, diff)
    m = re.search(r'Planskiss 1:\s*(\d+)', fp_text)
    skala = int(m.group(1))
    assert skala in (200, 250, 300, 400)
    assert 'Skorstenen under nock' in fp_text
    print('(a) OK: cc diff=%.4f, skala=1:%d' % (diff, skala))

    _rendera_pdf_alla_sidor(fp_pdf, '3_Fasadritning', dpi=120)

    print('\n=== (b) kontrollplan ===')
    doc = fitz.open(stream=kp_pdf, filetype='pdf')
    kp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_text)
    assert 'Vedspisar' not in kp_text, 'Vedspisar i kontrollplan'
    assert '\u00c5kersberga' not in kp_text, 'Akersberga i kontrollplan'
    assert 'K\u00e4lla:' in kp_text, 'Kalla saknas'
    print('(b) OK')

    print('\n=== (d) Leaflet ===')
    st_h, body_h = _get(BAS + '/', cookie)
    assert st_h == 200
    html = body_h.decode('utf-8')
    assert '/static/vendor/leaflet/1.9.4/leaflet.js' in html, \
        'leaflet vendor-path saknas'
    assert 'unpkg' not in html, 'unpkg kvar i HTML'
    sha_root = os.path.join(HAR, '..', '..', 'static', 'vendor', 'leaflet',
                             '1.9.4', 'SHA256SUMS')
    sha_map = {}
    with open(sha_root, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(None, 1)
            if len(parts) == 2:
                sha_map[parts[1]] = parts[0]
    print('SHA256SUMS:', len(sha_map), 'filer')
    for relfil in ['leaflet.css', 'leaflet.js',
                    'images/layers.png', 'images/layers-2x.png',
                    'images/marker-icon.png',
                    'images/marker-icon-2x.png',
                    'images/marker-shadow.png']:
        url = BAS + '/static/vendor/leaflet/1.9.4/' + relfil
        req = urllib.request.Request(url)
        req.add_header('Cookie', cookie)
        with urllib.request.urlopen(req, timeout=30) as r:
            assert r.status == 200, relfil
            data = r.read()
        sha = hashlib.sha256(data).hexdigest()
        assert sha == sha_map.get(relfil), (relfil, sha, sha_map.get(relfil))
    print('(d) OK: Leaflet sha256 matchar SHA256SUMS')

    print('\n=== (e) HTML + eldstad.js ===')
    vs = re.findall(r"['\"]+(?:[^'\"]*\.(?:js|css))\?v=([^'\"&]+)['\"]+", html)
    vs_set = sorted(set(vs))
    print('alla ?v=-varden i HTML:', vs_set)
    with open(os.path.join(HAR, '..', '..', 'static', 'index.html'),
              'r', encoding='utf-8') as f:
        index_html = f.read()
    main_vs = re.findall(
        r"['\"]+(?:[^'\"]*\.(?:js|css))\?v=([^'\"&]+)['\"]+", index_html)
    main_v = sorted(set(main_vs))
    print('main index.html ?v=:', main_v)
    assert vs_set == main_v, '?v= avviker server vs main: %s vs %s' % (
        vs_set, main_v)
    assert "placeholder='t.ex. BRYGGAN'" in html or \
        'placeholder="t.ex. BRYGGAN"' in html, 'BRYGGAN-placeholder saknas'
    assert 'STOCKHOLM' not in html, 'STOCKHOLM-placeholder kvar'
    assert "id='eld-kund-btn'" in html or 'id="eld-kund-btn"' in html, \
        'eld-kund-btn saknas'
    assert 'Skicka handlingarna till kunden' in html, \
        'Skicka handlingarna-text saknas'
    assert "id='eld-zip-link'" in html or 'id="eld-zip-link"' in html, \
        'zip-lanken saknas'

    v_val = vs_set[0]
    st_e, body_e = _get(BAS + '/js/eldstad.js?v=' + v_val, cookie)
    assert st_e == 200
    js = body_e.decode('utf-8')
    missing_js = []
    for mark in ['innervagg_avstand_m',
                 'V\\u00e4nster och h\\u00f6ger r\\u00e4knas']:
        if mark not in js:
            missing_js.append(mark)
    print('eldstad.js saknar:', missing_js)
    # 'Justera skorsten'/'Justera tak' finns i index.html, inte i eldstad.js.
    html_justera_sk = 'Justera skorsten' in html
    html_justera_tak = 'Justera tak' in html
    js_justera_sk = 'Justera skorsten' in js
    js_justera_tak = 'Justera tak' in js
    print('index.html har Justera skorsten=%s Justera tak=%s' % (
        html_justera_sk, html_justera_tak))
    print('eldstad.js har Justera skorsten=%s Justera tak=%s' % (
        js_justera_sk, js_justera_tak))
    assert not missing_js, 'eldstad.js saknar: %s' % missing_js
    print('(e) OK: index.html ?v matchar main, BRYGGAN/eld-kund-btn/eld-zip-link ok,')
    print('       eldstad.js innehaller innervagg_avstand_m och Vanster/Hoger-texten')
    print('       AVVIKELSE: Justera skorsten/tak finns i index.html, inte eldstad.js')

    print('\n=== (f) NVI 3000 yttermatt_bredd_m = 0.224 ===')
    s1, b1 = _get(BAS + '/api/produkter/skorsten/modeller?varumarke=NVI',
                   cookie)
    assert s1 == 200
    mj = json.loads(b1.decode('utf-8'))
    mod_lista = mj if isinstance(mj, list) else mj.get('modeller', [])
    nvi3000 = next((m for m in mod_lista
                     if isinstance(m, dict) and m.get('modell') == 'NVI 3000'),
                    None)
    assert nvi3000, 'NVI 3000 saknas: %s' % mod_lista
    print('NVI 3000 yttermatt_bredd_m =', nvi3000.get('yttermatt_bredd_m'))
    assert abs(float(nvi3000['yttermatt_bredd_m']) - 0.224) < 1e-6, \
        'yttermatt_bredd_m != 0.224: %s' % nvi3000['yttermatt_bredd_m']
    print('(f) OK: NVI 3000 yttermatt_bredd_m = 0.224')

    print('\n=== (g) generate NVI 3000 + innervagg hoger 0.60 ===')
    innerv_extra = {
        'innervagg_finns': 'ja',
        'innervagg_sidor': 'hoger',
        'innervagg_brannbar': 'ja',
        'innervagg_avstand_m': json.dumps({'hoger': 0.60}),
    }
    res_g = _generate(cookie, sk_produkt_id=NVI3000_ID, extra=innerv_extra)
    print('generate (g): status=%s tid=%.2fs' % (res_g.get('status'),
                                                   res_g.get('tid')))
    assert res_g.get('status') == 200, 'generate (g) fail: %s' % res_g.get('json')
    zip_g_bytes = _hamta_zip(cookie, res_g['json'])
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_g_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_g_bytes)) as zf:
        zm_g = sorted(zf.namelist())
        print('zip_g-medlemmar:', zm_g)
        namn_pr = next((n for n in zm_g if 'Planritning' in n), None)
        namn_fp_g = next((n for n in zm_g if 'Fasadritning' in n), None)
        namn_dop_sk = next((n for n in zm_g
                             if 'Prestandadeklaration_skorsten' in n), None)
        pr_pdf = zf.read(namn_pr) if namn_pr else None
        fp_g_pdf = zf.read(namn_fp_g) if namn_fp_g else None
        dop_sk_bytes = zf.read(namn_dop_sk) if namn_dop_sk else None
    assert pr_pdf, 'planritning saknas'
    assert fp_g_pdf, 'fasadritning saknas'
    assert dop_sk_bytes, 'skorsten-DoP saknas'
    with open(os.path.join(HAR, '2_Planritning.pdf'), 'wb') as f:
        f.write(pr_pdf)
    with open(os.path.join(HAR, '3_Fasadritning_g.pdf'), 'wb') as f:
        f.write(fp_g_pdf)
    with open(os.path.join(HAR, 'dop_skorsten.pdf'), 'wb') as f:
        f.write(dop_sk_bytes)
    doc_pr = fitz.open(stream=pr_pdf, filetype='pdf')
    pr_text = '\n'.join(p.get_text() for p in doc_pr)
    doc_pr.close()
    doc_fp_g = fitz.open(stream=fp_g_pdf, filetype='pdf')
    fp_g_text = '\n'.join(p.get_text() for p in doc_fp_g)
    doc_fp_g.close()
    with open(os.path.join(HAR, 'planritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(pr_text)
    with open(os.path.join(HAR, 'fasadritning_g_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_g_text)
    print('planritning innehall-check:')
    for mark in ['PLANRITNING', 'A-01', 'T\u00e4by kommun',
                 '0,60 m', 'sett framif\u00e5n',
                 'sett framif\u00f6r', 'sett framifr\u00e5n']:
        print('  "%s" in pr_text: %s' % (mark, mark in pr_text))
    assert 'PLANRITNING' in pr_text, 'PLANRITNING saknas'
    assert 'A-01' in pr_text, 'A-01 saknas'
    assert 'T\u00e4by kommun' in pr_text, 'Taby kommun saknas i planritning'
    assert '0,60 m' in pr_text, '0,60 m saknas'
    assert 'sett framifr\u00e5n' in pr_text or \
        'sett framifr\u00c3\u00a5n' in pr_text, 'sett framifran saknas'
    assert 'Stockholm' not in pr_text, 'Stockholm kvar i planritning'
    print('  OK: planritning')
    print('fasadritning (g) innehall-check:')
    assert 'Skorsten 0,22 m' in fp_g_text, \
        '"Skorsten 0,22 m" saknas i fasadritning_g'
    assert 'T\u00e4by kommun' in fp_g_text, \
        'Taby kommun saknas i fasadritning_g'
    print('  OK: fasadritning_g har "Skorsten 0,22 m" och "Taby kommun"')
    pngs_pr = _rendera_pdf_alla_sidor(pr_pdf, '2_Planritning', dpi=120)
    doc_fp_g = fitz.open(stream=fp_g_pdf, filetype='pdf')
    p1 = doc_fp_g[0]
    pix = p1.get_pixmap(dpi=120)
    pix.save(os.path.join(HAR, '3_Fasadritning_g_sida1.png'))
    doc_fp_g.close()
    print('(g) OK: planritning + fasadritning renderade (120 dpi)')

    print('\n=== (h) DoP skorsten sha256 ===')
    sha_zip = hashlib.sha256(dop_sk_bytes).hexdigest()
    print('DoP skorsten sha256 (zip) =', sha_zip)
    # Jamfor mot DB
    try:
        import dotenv
        dotenv.load_dotenv(os.path.join(HAR, '..', '..', '.env'))
        os.environ.setdefault('LM_CLIENT_ID', 'dummy')
        os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
        os.environ.setdefault('STORAGE_BACKEND', 'auto')
        from startklart.db import query as _q
        rows = _q(
            "SELECT sha256 FROM dokument WHERE produkt_id = %s"
            " AND doktyp = 'dop'",
            (NVI3000_ID,))
        sha_db = rows[0]['sha256'] if rows else None
        print('DoP skorsten sha256 (DB) =', sha_db)
        assert sha_zip == sha_db, 'sha256 avviker: zip=%s db=%s' % (
            sha_zip, sha_db)
        print('(h) OK: sha256 zip == db')
    except Exception as e:
        print('(h) AVVIKELSE: DB-jamforelse misslyckades: %s' % e)
        raise

    print('\n=== (i) POST /api/mejl/kund/skicka med ogiltig e-post ===')
    # Forst: skaffa ett run_id via generate.
    run_id = res_g['json'].get('run_id')
    assert run_id, 'run_id saknas'
    st_m, body_m = _post_json(
        BAS + '/api/mejl/kund/skicka',
        {'run_id': run_id, 'kund_epost': 'a b@x'}, cookie)
    print('status=%s body=%s' % (st_m, body_m[:200]))
    assert 400 <= st_m < 500, 'forvantade 4xx, fick %s' % st_m
    try:
        bj = json.loads(body_m.decode('utf-8'))
        txt = json.dumps(bj, ensure_ascii=False)
    except Exception:
        txt = body_m.decode('utf-8', errors='replace')
    assert any(c in txt for c in '\u00e5\u00e4\u00f6') or \
        'ogiltig' in txt.lower() or 'e-post' in txt.lower(), \
        'ingen svensk text: %s' % txt
    print('(i) OK: 4xx med svensk text')

    print('\n=== (j) skarmbildens fall: cc ca 0,77, befintlig 1,0 m ===')
    # Syntetisk rektangel 10 x 8.70 m (som enhetstest 544), origo godtycklig.
    _TESTPOLY = [
        [100.0, 100.0], [110.0, 100.0],
        [110.0, 108.70], [100.0, 108.70],
    ]
    # skorsten_x=5.0, y=3.58 -> cc=|4.35-3.58|=0.77
    _TPX = '5.0'
    _TPY = '3.58'

    def _preview_j(hojd_over_tak):
        fields = [
            ('kommun_kod', '0160'),
            ('beteckning', 'TEST 1:1'),
            ('rokkanal_typ', 'befintlig'),
            ('polygon_json', json.dumps(_TESTPOLY)),
            ('placement_x', _TPX),
            ('placement_y', _TPY),
            ('takform', 'sadeltak'),
            ('vagghojd_m', '2,7'),
            ('taklutning_grader', '27'),
            ('befintlig_skorsten_hojd_over_tak_m', hojd_over_tak),
        ]
        body = '&'.join(
            urllib.parse.quote(k, safe='') + '='
            + urllib.parse.quote(v, safe='')
            for k, v in fields
        ).encode('ascii')
        req = urllib.request.Request(
            BAS + '/api/eldstad/fasad_forhandsvisning', data=body)
        req.add_header('Content-Type',
                        'application/x-www-form-urlencoded')
        req.add_header('Cookie', cookie)
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode('utf-8'))

    pv_j1 = _preview_j('1.0')
    meta_j1 = pv_j1['meta']
    print('cc=%s uppfyllt=%s nvi_fall=%s over_tak=%s' % (
        meta_j1.get('avstand_cc_nock_m'), meta_j1.get('uppfyllt'),
        meta_j1.get('nvi_fall'),
        meta_j1.get('skorsten_over_takbelaggning_m')))
    assert meta_j1.get('uppfyllt') is True, \
        '1.0 m: forvantade uppfyllt=true, fick %s' % meta_j1.get('uppfyllt')

    # ANMARKNINGAR-kontroll: anrop rita_fasadritning direkt (samma kod som API).
    import dotenv as _dot
    _dot.load_dotenv(os.path.join(HAR, '..', '..', '.env'))
    os.environ.setdefault('LM_CLIENT_ID', 'dummy')
    os.environ.setdefault('LM_CLIENT_SECRET', 'dummy')
    os.environ.setdefault('STORAGE_BACKEND', 'auto')
    from startklart.generators.fasadritning import rita_fasadritning as _rf
    _d_j1 = dict(
        kommunnamn='T\u00e4by', beteckning='TEST 1:1',
        langd_m=10.0, bredd_m=8.70, takform='sadeltak',
        vagghojd_m=2.70, taklutning_grader=27.0, nockhojd_m=4.92,
        skorsten_over_nock_m=None,
        skorsten_x_m=5.0, skorsten_y_m=3.58,
        polygon=[(0, 0), (10, 0), (10, 8.70), (0, 8.70)],
        skorsten_punkt=(5.0, 3.58),
        rokkanal_typ='befintlig', _utanpa_nearest=None,
        befintlig_skorsten_hojd_over_tak_m=1.0,
        skorsten_bredd_m=0.25,
    )
    pdf_j1, _, meta_lok = _rf(_d_j1)
    with open(os.path.join(HAR, '3_Fasadritning_j1.pdf'), 'wb') as f:
        f.write(pdf_j1)
    import pymupdf as _pm
    doc = _pm.open(stream=pdf_j1, filetype='pdf')
    fp_j_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_j1_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_j_text)
    print('lokal rita_fasadritning: uppfyllt=%s marginal=%s' % (
        meta_lok.get('uppfyllt'), meta_lok.get('marginal_m')))
    assert meta_lok.get('uppfyllt') is True
    assert 'Uppfyller inte kravet' not in fp_j_text, \
        'ANMARKNINGAR har "Uppfyller inte kravet" for 1,0 m'
    print('(j1) OK: 1,0 m -> uppfyllt=true, ingen "Uppfyller inte kravet"')

    print('\n=== (j2) 0,95 m -> uppfyllt=false ===')
    pv_j2 = _preview_j('0.95')
    meta_j2 = pv_j2['meta']
    print('uppfyllt=%s over_tak=%s' % (
        meta_j2.get('uppfyllt'),
        meta_j2.get('skorsten_over_takbelaggning_m')))
    assert meta_j2.get('uppfyllt') is False, \
        '0.95 m: forvantade uppfyllt=false, fick %s' % meta_j2.get('uppfyllt')
    print('(j2) OK: 0,95 m -> uppfyllt=false')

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
            'zip_g_namn': zm_g,
            'planskiss_skala': skala,
            'nvi3000_yttermatt_bredd_m': nvi3000.get('yttermatt_bredd_m'),
            'dop_skorsten_sha256_zip': sha_zip,
            'cache_version': v_val,
            'uppfyllt_1_0': meta_j1.get('uppfyllt'),
            'uppfyllt_0_95': meta_j2.get('uppfyllt'),
        }, f, ensure_ascii=False, indent=2)

    print('\n=== (a)-(j) ALLT OK ===')


if __name__ == '__main__':
    main()
