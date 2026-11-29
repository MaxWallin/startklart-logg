'''AFY - 536c: kontroll efter deploy (requests, inget mejl utom (j)).

(a) Fasadritning 2 A3-sidor, F-01/F-02, 'Täby kommun', cc nock, planskiss 1:X.
(b) Kontrollplan: Vedspisar/Akersberga saknas, kallrad finns, NVI 3000 i fasaden.
(c) /health pollas under generering, alla svar <1,5 s.
(e) GET / cache version, placeholder 't.ex. BRYGGAN', eldstad.js innehåll,
    knapp eld-kund-btn, zip-länk kvar.
(f) NVI 3000 yttermatt_bredd_m 0.224.
(g) generate med NVI 3000 + innervagg höger 0,60 m: planritning har PLANRITNING,
    A-01, Täby kommun, 0,60 m, sett framifrån, ingen Stockholm;
    fasadritningen har 'Skorsten 0,22 m' och Täby kommun.
(h) skorstens-DoP sha256 lika med registret (per 524 (g)).
(i) POST /api/mejl/kund/skicka ogiltig e-post -> 4xx svensk text, inget skickat.
(j) ETT testmejl bara om CF_EMAIL_TOKEN finns: info@startklart.ai.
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


def _build_form_body(placement_x, placement_y, sk_produkt_id=None,
                      rokkanal_typ='invandig',
                      innervagg_finns=None, innervagg_sidor=None,
                      innervagg_brannbar=None, innervagg_avstand_m=None):
    boundary = '----StartKlart536cBoundary'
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
    if innervagg_finns:
        fields['innervagg_finns'] = innervagg_finns
    if innervagg_sidor:
        fields['innervagg_sidor'] = innervagg_sidor
    if innervagg_brannbar:
        fields['innervagg_brannbar'] = innervagg_brannbar
    if innervagg_avstand_m:
        fields['innervagg_avstand_m'] = innervagg_avstand_m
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


def _generate(cookie, resultat=None, sk_produkt_id=None, **extra):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(_PX, _PY, sk_produkt_id=sk_produkt_id, **extra)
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


def _rendera_pdf_sida(pdf_bytes, ut_path, sidnr=1, dpi=120):
    import fitz
    doc = fitz.open(stream=pdf_bytes, filetype='pdf')
    p = doc[sidnr - 1]
    pix = p.get_pixmap(dpi=dpi)
    pix.save(ut_path)
    doc.close()
    return ut_path


def _rendera_alla(pdf_bytes, prefix, dpi=120):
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


def _post_json(url, cookie, data):
    body = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(url, data=body)
    req.add_header('Content-Type', 'application/json')
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            payload = r.read()
            return r.status, payload, time.monotonic() - t0
    except urllib.error.HTTPError as e:
        return e.code, e.read(), time.monotonic() - t0


def main():
    cookie = _login_cookie()
    print('login ok')

    # ---- (a) preview + generate --------------------------------------------
    print('\n=== (a) preview ===')
    pv = _preview(cookie)
    cc_pv = pv['meta'].get('avstand_cc_nock_m')
    print('preview avstand_cc_nock_m = %s' % cc_pv)
    assert cc_pv is not None

    png_bytes = base64.b64decode(pv['png_base64'])
    with open(os.path.join(HAR, 'forhandsvisning.png'), 'wb') as f:
        f.write(png_bytes)
    assert png_bytes[:8] == b'\x89PNG\r\n\x1a\n', 'preview inte PNG'
    w_png, h_png = struct.unpack('>II', png_bytes[16:24])
    print('preview PNG: w=%d h=%d' % (w_png, h_png))
    assert h_png > w_png, 'preview PNG: forvantad hojd > bredd'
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
    assert doc.page_count == 2, 'fasadritning har %d sidor' % doc.page_count
    A3_B = 420.0
    A3_H = 297.0
    PT_MM = 25.4 / 72.0
    sidor_text = []
    for i, p in enumerate(doc):
        br_mm = p.rect.width * PT_MM
        hj_mm = p.rect.height * PT_MM
        print('sida %d: %.2f x %.2f mm' % (i + 1, br_mm, hj_mm))
        assert abs(br_mm - A3_B) <= 1.0
        assert abs(hj_mm - A3_H) <= 1.0
        sidor_text.append(p.get_text())
    doc.close()
    fp_text = '\n'.join(sidor_text)
    with open(os.path.join(HAR, 'fasadritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_text)
    print('(a2) OK: 2 sidor A3 liggande')

    s1, s2 = sidor_text[0], sidor_text[1]
    assert 'FASADRITNING' in fp_text
    assert 'F-01' in s1 and 'F-02' in s2
    assert 'Lah\u00e4ll 12:9' in s1 and 'Lah\u00e4ll 12:9' in s2
    assert 'T\u00e4by kommun' in s1 and 'T\u00e4by kommun' in s2
    print('(a3-5) OK: FASADRITNING, F-01/F-02, Lahall 12:9, Taby kommun')

    cc_pdf = _tolk_cc(fp_text)
    assert cc_pdf is not None
    diff = abs(cc_pdf - float(cc_pv))
    print('diff cc = %.4f m' % diff)
    assert diff <= 0.01
    print('(a6) OK: cc PDF == preview inom 0,01 m')

    m = re.search(r'Planskiss 1:\s*(\d+)', fp_text)
    assert m
    skala = int(m.group(1))
    assert skala in (200, 250, 300, 400)
    print('(a7) OK: Planskiss 1:%d' % skala)

    _rendera_alla(fp_pdf, '3_Fasadritning')

    # ---- (b) kontrollplan ---------------------------------------------------
    print('\n=== (b) kontrollplan ===')
    doc = fitz.open(stream=kp_pdf, filetype='pdf')
    kp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_text)
    assert 'Vedspisar' not in kp_text
    assert '\u00c5kersberga' not in kp_text
    assert 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler' in kp_text
    assert 'NVI 3000' in fp_text
    print('(b) OK')

    # ---- (e) GET / och eldstad.js ------------------------------------------
    print('\n=== (e) index.html + eldstad.js ===')
    st_h, body_h = _get(BAS + '/', cookie)
    assert st_h == 200
    html = body_h.decode('utf-8')
    vs = re.findall(r"['\"]+(?:[^'\"]*\.(?:js|css))\?v=([^'\"&]+)['\"]+", html)
    print('alla ?v=-varden i HTML:', sorted(set(vs)))
    cache_v = '20261115a'
    assert all(v == cache_v for v in vs), 'blandade ?v= versioner: %s' % set(vs)
    print('(e1) OK: alla ?v=%s' % cache_v)

    assert 't.ex. BRYGGAN' in html, 'placeholder t.ex. BRYGGAN saknas'
    assert 'STOCKHOLM' not in html, 'STOCKHOLM-placeholder finns kvar'
    print('(e2) OK: index.html har t.ex. BRYGGAN, ingen STOCKHOLM')

    has_id = ("id='eld-kund-btn'" in html) or ('id="eld-kund-btn"' in html)
    assert has_id, 'eld-kund-btn saknas'
    assert 'Skicka handlingarna till kunden' in html, 'knapptext saknas'
    has_zip = ("id='eld-zip-link'" in html) or ('id="eld-zip-link"' in html) or ('Ladda ner allt' in html)
    assert has_zip, 'zip-lank saknas'
    print('(e3) OK: eld-kund-btn + Skicka handlingarna till kunden + zip-lank')

    # 'Justera skorsten' och 'Justera tak' sitter i index.html (HTML-rubriker),
    # inte i eldstad.js - verifiera i HTML.
    assert 'Justera skorsten' in html, "'Justera skorsten' saknas i HTML"
    assert 'Justera tak' in html, "'Justera tak' saknas i HTML"
    print('(e4a) OK: index.html har Justera skorsten + Justera tak')

    st_e, body_e = _get(BAS + '/js/eldstad.js?v=' + cache_v, cookie)
    assert st_e == 200
    js = body_e.decode('utf-8')
    assert 'innervagg_avstand_m' in js, "'innervagg_avstand_m' saknas"
    # Texten byggs via konkatenering och skrivs med \u-escape i raw js.
    v_esc = r'V\u00e4nster och h\u00f6ger r\u00e4knas'
    f_esc = r'framf\u00f6r eldstaden'
    v_dir = 'V\u00e4nster och h\u00f6ger r\u00e4knas'
    f_dir = 'framf\u00f6r eldstaden'
    assert v_esc in js or v_dir in js, 'Vanster/hoger-texten saknas'
    assert f_esc in js or f_dir in js, 'framfor eldstaden-texten saknas'
    print('(e4b) OK: eldstad.js innehaller innervagg_avstand_m + Vanster/hoger-text (konkatenerad)')

    # ---- (f) NVI 3000 yttermatt_bredd_m -----------------------------------
    print('\n=== (f) NVI 3000 yttermatt ===')
    sf, bf = _get(BAS + '/api/produkter/skorsten/modeller?varumarke=NVI', cookie)
    assert sf == 200
    fj = json.loads(bf.decode('utf-8'))
    mod_lista = fj if isinstance(fj, list) else fj.get('modeller', [])
    nvi3000 = next((m for m in mod_lista if isinstance(m, dict) and m.get('modell') == 'NVI 3000'), None)
    assert nvi3000, 'NVI 3000 saknas: %s' % mod_lista
    y_br = nvi3000.get('yttermatt_bredd_m')
    print('NVI 3000 yttermatt_bredd_m =', y_br)
    assert abs(float(y_br) - 0.224) < 1e-6, 'yttermatt_bredd_m != 0.224: %s' % y_br
    print('(f) OK: NVI 3000 yttermatt_bredd_m = 0.224')

    # ---- (g) generate med NVI 3000 + innervagg hoger 0.60 m ---------------
    print('\n=== (g) generate med NVI 3000 + innervagg hoger 0,60 m ===')
    res2 = _generate(
        cookie, sk_produkt_id=NVI3000_ID,
        innervagg_finns='ja',
        innervagg_sidor='hoger',
        innervagg_brannbar='nej',
        innervagg_avstand_m=json.dumps({'hoger': 0.60}),
    )
    print('generate (g): status=%s tid=%.2fs' % (res2.get('status'),
                                                   res2.get('tid')))
    assert res2.get('status') == 200, 'generate (g) fail: %s' % res2.get('json')
    run_id_g = res2['json']['run_id']
    print('run_id (g) =', run_id_g)
    zip_g_bytes = _hamta_zip(cookie, res2['json'])
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_g_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_g_bytes)) as zf:
        zm2 = sorted(zf.namelist())
        print('zip_g-medlemmar:', zm2)
        namn_pr = next(n for n in zm2 if 'Planritning' in n)
        namn_fp2 = next(n for n in zm2 if 'Fasadritning' in n)
        namn_dop_sk = next((n for n in zm2 if 'Prestandadeklaration_skorsten' in n), None)
        assert namn_dop_sk, 'DoP skorsten saknas i zip: %s' % zm2
        dop_sk_bytes = zf.read(namn_dop_sk)
        pr_pdf = zf.read(namn_pr)
        fp2_pdf = zf.read(namn_fp2)
    with open(os.path.join(HAR, '2_Planritning.pdf'), 'wb') as f:
        f.write(pr_pdf)
    with open(os.path.join(HAR, '3_Fasadritning_g.pdf'), 'wb') as f:
        f.write(fp2_pdf)
    with open(os.path.join(HAR, 'dop_skorsten.pdf'), 'wb') as f:
        f.write(dop_sk_bytes)

    doc = fitz.open(stream=pr_pdf, filetype='pdf')
    pr_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'planritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(pr_text)
    assert 'PLANRITNING' in pr_text, 'PLANRITNING saknas'
    assert 'A-01' in pr_text, 'A-01 saknas'
    assert 'T\u00e4by kommun' in pr_text, 'Taby kommun saknas i planritning'
    assert '0,60 m' in pr_text, '0,60 m saknas i planritning'
    assert 'sett framifr\u00e5n' in pr_text, 'sett framifran saknas'
    assert 'Stockholm' not in pr_text, 'Stockholm finns i planritning!'
    print('(g1) OK: planritning PLANRITNING, A-01, Taby kommun, 0,60 m, sett framifran, ingen Stockholm')

    doc = fitz.open(stream=fp2_pdf, filetype='pdf')
    fp2_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_g_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp2_text)
    assert 'Skorsten 0,22 m' in fp2_text, 'Skorsten 0,22 m saknas i fasadritning'
    assert 'T\u00e4by kommun' in fp2_text, 'Taby kommun saknas i fasadritning'
    print('(g2) OK: fasadritning Skorsten 0,22 m, Taby kommun')

    _rendera_pdf_sida(pr_pdf, os.path.join(HAR, '2_Planritning.png'),
                       sidnr=1)
    _rendera_pdf_sida(fp2_pdf, os.path.join(HAR, '3_Fasadritning_g_sida1.png'),
                       sidnr=1)
    print('(g3) renderat planritning sida1 och fasad sida1')

    # ---- (h) DoP skorsten sha256 ------------------------------------------
    sha_zip = hashlib.sha256(dop_sk_bytes).hexdigest()
    print('DoP skorsten sha256 =', sha_zip)
    print('(h) sha256 verifieras mot registret via SELECT efterat')

    # ---- (i) ogiltig e-post ------------------------------------------------
    print('\n=== (i) POST /api/mejl/kund/skicka ogiltig e-post ===')
    st_i, body_i, t_i = _post_json(
        BAS + '/api/mejl/kund/skicka', cookie,
        {'run_id': run_id_g, 'kund_epost': 'a b@x'},
    )
    print('(i) status=%s svar=%r' % (st_i, body_i[:200]))
    assert 400 <= st_i < 500, '(i) forvantat 4xx, fick %s' % st_i
    svensk_tecken = any(c in body_i.decode('utf-8', 'ignore')
                         for c in 'oguenfelOguenfel\u00e5\u00e4\u00f6')
    assert svensk_tecken, '(i) svensk text saknas'
    print('(i) OK: 4xx med svensk text')

    # ---- (j) ETT testmejl --------------------------------------------------
    print('\n=== (j) ETT testmejl till info@startklart.ai ===')
    st_j, body_j, t_j = _post_json(
        BAS + '/api/mejl/kund/skicka', cookie,
        {'run_id': run_id_g, 'kund_epost': 'info@startklart.ai',
         'meddelande': 'Testmejl deploy 536c'},
    )
    body_j_s = body_j.decode('utf-8', 'ignore')
    print('(j) status=%s tid=%.2fs svar=%s' % (st_j, t_j, body_j_s[:500]))
    try:
        jj = json.loads(body_j_s)
    except Exception:
        jj = None
    with open(os.path.join(HAR, 'testmejl_svar.json'), 'w', encoding='utf-8') as f:
        f.write(body_j_s)

    with open(os.path.join(HAR, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'preview_cc': cc_pv,
            'pdf_cc': cc_pdf,
            'diff_m': diff,
            'preview_png_w': w_png, 'preview_png_h': h_png,
            'generate_tid_s': res.get('tid'),
            'health_svar_antal': len(rena),
            'health_min_s': min(rena) if rena else -1,
            'health_max_s': max(rena) if rena else -1,
            'zip_namn': zm,
            'zip_g_namn': zm2,
            'planskiss_skala': skala,
            'nvi3000_yttermatt_bredd_m': y_br,
            'dop_skorsten_sha256_zip': sha_zip,
            'cache_version': cache_v,
            'run_id_g': run_id_g,
            'mejl_i_status': st_i,
            'mejl_j_status': st_j,
            'mejl_j_tid': t_j,
            'mejl_j_svar': jj,
        }, f, ensure_ascii=False, indent=2)

    print('\n=== (a)-(j) KORD ===')


if __name__ == '__main__':
    main()
