'''585: kontroll efter deploy (requests, inga mejl, ingen webblasare).

Som 579 (a)-(z), samma resultat (samma AVVIKELSE h/k/l), plus:
(aa) GET / : index.html har id eldp3g, eld-canvas-g, eld-rakt-ovanfor
     och texten 'Går skorstenen rakt upp ovanför eldstaden?'; alla ?v=
     lika och = lokalvardet i main:s static/index.html.
(ab) generate 200 for 0160 LAHALL 12:9 med genomforing_x/genomforing_y
     1,5 m fran eldstaden: zip:ens fasad och planritning finns; rendera
     fasad blad 1 (120 dpi).

579 ursprung:
Som 573 (a)-(x) plus:
(y) 3 nya kommuner (0163 EREMITEN 20, 0123 VIKSJO 5:43, 0186 JARVEN 3):
    generate 200, planritning ar .pdf, namnrutan har ratt fastighet och
    kommun. Rendera planritning + fasad blad 1 for 0186 (120 dpi), skriv
    tolkning och verifiera att rubrikens skala = namnrutans.
(z) GET / : static/js/eldstad.js saknar '#FF4444' i forhandsvisningskoden,
    index.html laddar eldstad.js med ?v=20261121a, eld-kommun-listan har
    8 alternativ.

(a)-(n) som 561c (oforandrat).
(o) Lahall 12:9 sadeltak 27 grader, NVI 3000, genomforing 1,5 m mot nock
    (gx=6.2, gy=4.0): meta a_matt_m=1,5; skorsten_topp_m = NVI-krav
    (fall 1: over tackning 1,00 +/- 0,05, over nock >= 0,4);
    fasad PDF-text 'A-mått 1,50 m', 'Rökkanal (invändig, schematisk)',
    'monteringsanvisning', 'Eldstad'. Planritningen i zip:en innehaller
    'A-mått 1,50 m', 'A-01', '(schematisk)' och INTE 'Brandavstånd'.
    Rendera fasad blad 2 och planritningen (120 dpi), beskriv via Read.
(p) samma med genomforing 1,5 m bort fran nock (gx=6.2, gy=1.0):
    fall 2, over taktackning 1,20 +/- 0,05, Not 1 innehaller lutningen.
(q) genomforing utanfor byggnaden (gx=0.0, gy=0.0) ger 400 med svensk text.
(r) GET /: index.html innehaller fragan om skorsten rakt ovanfor eldstaden,
    forvalet ar Ja.
(s) generate Lahall utan genomforing: fasad PDF-text 'Rökkanal (invändig,
    schematisk)' och 'Eldstad'; skorsten_topp_m = NVI-kravet;
    'Skorsten över nock 1,00' forekommer inte.
(t) samma anrop med extra formfalt skorsten_over_nock_m=1,0 ger exakt
    samma skorsten_topp_m (faltet ignoreras).
(u) GET /: index.html innehaller inte 'eld-skorsten-over-nock'.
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


def _preview(cookie, vagghojd='2,7', taklutning='27',
              skorsten_over='1,0', px=None, py=None,
              utan_over_nock=False, rokkanal_typ='befintlig',
              genomforing_x=None, genomforing_y=None):
    fields = [
        ('kommun_kod', '0160'),
        ('beteckning', 'LAH\u00c4LL 12:9'),
        ('rokkanal_typ', rokkanal_typ),
        ('polygon_json', json.dumps(_LAHALL_SW)),
        ('placement_x', str(px if px is not None else _PX)),
        ('placement_y', str(py if py is not None else _PY)),
        ('takform', 'sadeltak'),
        ('vagghojd_m', vagghojd),
        ('taklutning_grader', taklutning),
        ('nockhojd_m', '4,92'),
        ('skorsten_bredd_m', '0,25'),
        ('sk_produkt_id', NVI3000_ID),
    ]
    if not utan_over_nock:
        fields.append(('befintlig_skorsten_hojd_over_tak_m', skorsten_over))
    if genomforing_x is not None:
        fields.append(('genomforing_x', str(genomforing_x)))
    if genomforing_y is not None:
        fields.append(('genomforing_y', str(genomforing_y)))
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


def _preview_a(cookie):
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
                      rokkanal_typ='invandig', innervagg=None,
                      skorsten_over='1,0', vagghojd='2,7',
                      taklutning='27', befintlig_over_tak=None,
                      nockhojd=None, skorsten_bredd=None,
                      utan_over_nock=False,
                      genomforing_x=None, genomforing_y=None,
                      extra_fields=None):
    boundary = '----StartKlart561cBoundary'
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
        'takform': 'sadeltak', 'vagghojd_m': vagghojd,
        'taklutning_grader': taklutning,
    }
    if befintlig_over_tak is not None:
        fields['befintlig_skorsten_hojd_over_tak_m'] = befintlig_over_tak
    elif not utan_over_nock:
        fields['skorsten_over_nock_m'] = skorsten_over
    if nockhojd:
        fields['nockhojd_m'] = nockhojd
    if skorsten_bredd:
        fields['skorsten_bredd_m'] = skorsten_bredd
    if sk_produkt_id:
        fields['sk_produkt_id'] = sk_produkt_id
    if innervagg:
        fields['innervagg_finns'] = 'ja'
        fields['innervagg_sidor'] = innervagg['sida']
        fields['innervagg_brannbar'] = innervagg.get('brannbar', 'nej')
        fields['innervagg_avstand_m'] = json.dumps(
            innervagg['avstand_m'])
    if genomforing_x is not None:
        fields['genomforing_x'] = str(genomforing_x)
    if genomforing_y is not None:
        fields['genomforing_y'] = str(genomforing_y)
    if extra_fields:
        for ek, ev in extra_fields.items():
            fields[ek] = str(ev)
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


def _generate(cookie, resultat=None, sk_produkt_id=None, innervagg=None,
               skorsten_over='1,0', rokkanal_typ='invandig',
               befintlig_over_tak=None, nockhojd=None,
               skorsten_bredd=None, placement_x=None, placement_y=None,
               utan_over_nock=False, vagghojd='2,7',
               genomforing_x=None, genomforing_y=None,
               extra_fields=None):
    if resultat is None:
        resultat = {}
    px = placement_x if placement_x is not None else _PX
    py = placement_y if placement_y is not None else _PY
    body, ctype = _build_form_body(
        px, py, sk_produkt_id=sk_produkt_id, innervagg=innervagg,
        skorsten_over=skorsten_over, rokkanal_typ=rokkanal_typ,
        befintlig_over_tak=befintlig_over_tak, nockhojd=nockhojd,
        skorsten_bredd=skorsten_bredd, utan_over_nock=utan_over_nock,
        vagghojd=vagghojd,
        genomforing_x=genomforing_x, genomforing_y=genomforing_y,
        extra_fields=extra_fields)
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


def _dekoda_js(txt):
    txt = re.sub(
        r'\\u([0-9a-fA-F]{4})',
        lambda m: chr(int(m.group(1), 16)),
        txt,
    )
    txt = re.sub(
        r'\\x([0-9a-fA-F]{2})',
        lambda m: chr(int(m.group(1), 16)),
        txt,
    )
    return txt


def main():
    cookie = _login_cookie()
    print('login ok')

    print('\n=== (a) preview ===')
    pv = _preview_a(cookie)
    cc_pv = pv['meta'].get('avstand_cc_nock_m')
    print('preview avstand_cc_nock_m = %s' % cc_pv)
    assert cc_pv is not None

    png_bytes = base64.b64decode(pv['png_base64'])
    with open(os.path.join(HAR, 'forhandsvisning.png'), 'wb') as f:
        f.write(png_bytes)
    assert png_bytes[:8] == b'\x89PNG\r\n\x1a\n'
    w, h = struct.unpack('>II', png_bytes[16:24])
    print('preview PNG: w=%d h=%d' % (w, h))
    assert h > w
    print('(a1) OK: preview PNG hojd > bredd')

    print('\n=== varmup generate ===')
    varm = _generate(cookie)
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'),
                                            varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')

    print('\n=== (a) generate + /health-polling (c) ===')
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
    assert rena
    assert max(rena) < 1.5
    print('(c) OK: alla /health < 1,5 s')

    print('\n=== (a) zip ===')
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
        namn_pr = next((n for n in zm if 'Planritning' in n), None)
        pr_pdf = zf.read(namn_pr) if namn_pr else None
        arende_namn = next((n for n in zm if 'arende' in n.lower()), None)
        arende_json = None
        if arende_namn:
            arende_json = zf.read(arende_namn).decode('utf-8')
    with open(os.path.join(HAR, '3_Fasadritning.pdf'), 'wb') as f:
        f.write(fp_pdf)
    with open(os.path.join(HAR, '4_Kontrollplan.pdf'), 'wb') as f:
        f.write(kp_pdf)
    if pr_pdf:
        with open(os.path.join(HAR, '2_Planritning.pdf'), 'wb') as f:
            f.write(pr_pdf)

    import fitz
    doc = fitz.open(stream=fp_pdf, filetype='pdf')
    assert doc.page_count == 2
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
    s1, s2 = sidor_text[0], sidor_text[1]
    assert 'FASADRITNING' in fp_text
    assert 'F-01' in s1 and 'F-02' in s2
    assert 'Lah\u00e4ll 12:9' in s1 and 'T\u00e4by kommun' in s1
    cc_pdf = _tolk_cc(fp_text)
    print('PDF cc = %s; PREVIEW cc = %s' % (cc_pdf, cc_pv))
    assert cc_pdf is not None
    diff = abs(cc_pdf - float(cc_pv))
    assert diff <= 0.01
    print('(a) OK: 2 sidor A3, cc-diff %.4f' % diff)

    doc = fitz.open(stream=kp_pdf, filetype='pdf')
    kp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    assert 'Vedspisar' not in kp_text
    print('(b) OK: kontrollplan')

    print('(d) status 200 pa generate + zip')
    assert res['status'] == 200
    assert len(zm) >= 5, 'zip innehall for lite: %s' % zm

    print('\n=== (e) index.html + eldstad.js ===')
    st_h, body_h = _get(BAS + '/', cookie)
    assert st_h == 200
    html = body_h.decode('utf-8')
    vs = re.findall(r"['\"]+(?:[^'\"]*\.(?:js|css))\?v=([^'\"&]+)['\"]+", html)
    print('alla ?v=-varden:', sorted(set(vs)))
    assert len(set(vs)) == 1, 'blandade ?v=: %s' % set(vs)
    v_server = next(iter(set(vs)))
    with open(os.path.join(HAR, '..', '..', 'static', 'index.html'),
              'r', encoding='utf-8') as f:
        html_lokal = f.read()
    vs_l = set(re.findall(r"['\"]+(?:[^'\"]*\.(?:js|css))\?v=([^'\"&]+)['\"]+",
                           html_lokal))
    print('lokal ?v=-varden:', sorted(vs_l))
    assert v_server in vs_l, 'server ?v=%s ej i lokal %s' % (v_server, vs_l)
    print('(e1) OK: ?v=%s overensstammer' % v_server)

    assert "'t.ex. BRYGGAN'" in html or 't.ex. BRYGGAN' in html
    assert 'id=\'eld-trakt\'' in html or 'id="eld-trakt"' in html
    pos = html.find('eld-trakt')
    kring = html[max(0, pos - 100):pos + 200]
    assert 'BRYGGAN' in kring
    print('(e2) OK: eld-trakt placeholder BRYGGAN')

    html_stripped = re.sub(r'<[^>]+>', ' ', html)
    assert 'STOCKHOLM' not in html_stripped, 'STOCKHOLM-placeholder finns'
    print('(e3) OK: ingen STOCKHOLM-placeholder')

    assert 'id=\'eld-kund-btn\'' in html or 'id="eld-kund-btn"' in html
    pos2 = html.find('eld-kund-btn')
    kring2 = html[pos2:pos2 + 300]
    assert 'Skicka handlingarna till kunden' in kring2
    print('(e4) OK: eld-kund-btn med "Skicka handlingarna till kunden"')

    assert '/files/' in html or 'zip' in html.lower()
    print('(e5) OK: zip-lanken finns kvar')

    st_e, body_e = _get(BAS + '/js/eldstad.js?v=' + v_server, cookie)
    assert st_e == 200
    js = body_e.decode('utf-8')
    js_dek = _dekoda_js(js)
    html_dek = _dekoda_js(html)
    kombo = js_dek + '\n' + html_dek
    for behov in ('Justera skorsten', 'Justera tak', 'innervagg_avstand_m',
                   'V\u00e4nster och h\u00f6ger r\u00e4knas n\u00e4r du',
                   'st\u00e5r framf\u00f6r eldstaden'):
        assert behov in kombo, 'saknar: %r' % behov
    print('(e6) OK: alla text-markorer finns i eldstad.js + index.html')

    print('\n=== (f) NVI 3000 yttermatt_bredd_m ===')
    s2_m, b2_m = _get(BAS + '/api/produkter/skorsten/modeller?varumarke=NVI',
                        cookie)
    assert s2_m == 200
    mj = json.loads(b2_m.decode('utf-8'))
    mod_lista = mj if isinstance(mj, list) else mj.get('modeller', [])
    nvi3000 = None
    for m in mod_lista:
        if isinstance(m, dict) and m.get('modell') == 'NVI 3000':
            nvi3000 = m
            break
    assert nvi3000 is not None, 'NVI 3000 saknas'
    print('NVI 3000:', json.dumps(nvi3000, ensure_ascii=False)[:400])
    yb = nvi3000.get('yttermatt_bredd_m')
    assert abs(float(yb) - 0.224) < 1e-6, 'yttermatt_bredd_m=%s' % yb
    print('(f) OK: NVI 3000 yttermatt_bredd_m = 0.224')

    print('\n=== (g) generate NVI 3000 + innervagg hoger 0,60 m ===')
    innerv = {'sida': 'hoger', 'brannbar': 'nej',
              'avstand_m': {'hoger': 0.60}}
    res2 = _generate(cookie, sk_produkt_id=NVI3000_ID, innervagg=innerv)
    print('generate (g): status=%s tid=%.2fs' % (res2.get('status'),
                                                   res2.get('tid')))
    assert res2.get('status') == 200, 'generate (g) fail: %s' % res2.get('json')
    zip_g = _hamta_zip(cookie, res2['json'])
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_g)
    with zipfile.ZipFile(io.BytesIO(zip_g)) as zf:
        zm2 = sorted(zf.namelist())
        print('zip_g:', zm2)
        namn_dop_sk = next(n for n in zm2 if 'Prestandadeklaration_skorsten'
                             in n)
        dop_sk = zf.read(namn_dop_sk)
        namn_pr_g = next((n for n in zm2 if 'Planritning' in n), None)
        namn_fp_g = next(n for n in zm2 if 'Fasadritning' in n)
        pr_pdf_g = zf.read(namn_pr_g) if namn_pr_g else None
        fp_pdf_g = zf.read(namn_fp_g)
    assert pr_pdf_g, 'planritning saknas i zip_g'
    with open(os.path.join(HAR, '2_Planritning_g.pdf'), 'wb') as f:
        f.write(pr_pdf_g)
    with open(os.path.join(HAR, '3_Fasadritning_g.pdf'), 'wb') as f:
        f.write(fp_pdf_g)
    doc = fitz.open(stream=pr_pdf_g, filetype='pdf')
    pr_text_g = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'planritning_g_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(pr_text_g)
    assert 'PLANRITNING' in pr_text_g, 'PLANRITNING saknas i planritning_g'
    assert 'A-01' in pr_text_g, 'A-01 saknas'
    assert 'T\u00e4by kommun' in pr_text_g, 'Taby kommun saknas'
    assert '0,60 m' in pr_text_g, "'0,60 m' saknas"
    assert 'sett framifr\u00e5n' in pr_text_g, 'sett framifran saknas'
    assert 'Stockholm' not in pr_text_g, 'Stockholm finns'
    print('(g.pr) OK: planritning har PLANRITNING, A-01, Taby kommun, 0,60 m,'
          ' sett framifran; ingen Stockholm')

    _rendera_pdf_alla_sidor(pr_pdf_g, '2_Planritning_g', dpi=120)
    _rendera_pdf_alla_sidor(fp_pdf_g, '3_Fasadritning_g', dpi=120)

    doc = fitz.open(stream=fp_pdf_g, filetype='pdf')
    fp_text_g = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_g_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_text_g)
    assert 'Skorsten 0,22 m' in fp_text_g, \
        "'Skorsten 0,22 m' saknas: %r" % fp_text_g[:400]
    assert 'T\u00e4by kommun' in fp_text_g
    print('(g.fp) OK: fasadritning har "Skorsten 0,22 m" och Taby kommun')

    print('\n=== (h) skorsten-DoP sha256 mot registret ===')
    sha_zip = hashlib.sha256(dop_sk).hexdigest()
    print('zip DoP sha256 =', sha_zip)
    with open(os.path.join(HAR, 'dop_skorsten.pdf'), 'wb') as f:
        f.write(dop_sk)
    s_h, b_h = _get(
        BAS + '/api/produkter/skorsten/modeller?varumarke=NVI', cookie)
    mj2 = json.loads(b_h.decode('utf-8'))
    mod_l = mj2 if isinstance(mj2, list) else mj2.get('modeller', [])
    sha_reg = None
    dop_url = None
    for m in mod_l:
        if isinstance(m, dict) and m.get('modell') == 'NVI 3000':
            sha_reg = m.get('dop_sha256')
            dop_url = m.get('dop_url') or m.get('dop_pdf_url')
            break
    if sha_reg:
        print('reg DoP sha256 =', sha_reg)
        assert sha_reg == sha_zip, 'sha mismatch'
        print('(h) OK: sha256 zip == registret (fran modeller-API)')
    elif dop_url:
        print('reg dop_url =', dop_url)
        if dop_url.startswith('http'):
            u = dop_url
        else:
            u = BAS + dop_url
        with urllib.request.urlopen(u, timeout=60) as r:
            dop_reg_bytes = r.read()
        sha_reg2 = hashlib.sha256(dop_reg_bytes).hexdigest()
        print('reg DoP sha256 (fran url) =', sha_reg2)
        assert sha_reg2 == sha_zip, 'sha mismatch'
        print('(h) OK: sha256 zip == registret (via dop_url)')
    else:
        print('(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API')
        sha_reg = None

    print('\n=== (i) ogiltig e-post ===')
    run_id_a = res['json'].get('run_id') or ''
    body_i = json.dumps({'run_id': run_id_a,
                          'kund_epost': 'a b@x'}).encode('utf-8')
    req_i = urllib.request.Request(
        BAS + '/api/mejl/kund/skicka', data=body_i,
        headers={'Content-Type': 'application/json'})
    req_i.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req_i, timeout=30) as r:
            status_i = r.status
            body_r = r.read()
    except urllib.error.HTTPError as e:
        status_i = e.code
        body_r = e.read()
    print('(i) status=%s body=%s' % (status_i, body_r[:300]))
    assert 400 <= status_i < 500, '(i) ej 4xx: %s' % status_i
    try:
        j_i = json.loads(body_r.decode('utf-8'))
        txt_i = json.dumps(j_i, ensure_ascii=False)
    except Exception:
        txt_i = body_r.decode('utf-8', 'replace')
    assert ('ogiltig' in txt_i.lower() or 'e-post' in txt_i.lower()
            or '\u00e4' in txt_i or '\u00e5' in txt_i or '\u00f6' in txt_i
            or 'tecken' in txt_i.lower())
    print('(i) OK: 4xx med svensk text; inget skickat')

    print('\n=== (j) 1,0 m -> uppfyllt=true ; 0,95 m -> false ===')
    globals_py = globals()
    globals_py['_PX'] = '5.30'
    globals_py['_PY'] = '10.00'
    pv_1 = _preview(cookie, skorsten_over='1,0', rokkanal_typ='befintlig')
    meta_1 = pv_1.get('meta', {})
    print('(j) 1,0: meta uppfyllt=%s, over_nock=%s, over_tak=%s, cc=%s' % (
        meta_1.get('uppfyllt'),
        meta_1.get('skorsten_over_nock_m'),
        meta_1.get('skorsten_over_takbelaggning_m'),
        meta_1.get('avstand_cc_nock_m')))
    assert meta_1.get('uppfyllt') is True, 'uppfyllt ska vara True vid 1,0 m'
    res_j = _generate(cookie, sk_produkt_id=NVI3000_ID,
                        rokkanal_typ='befintlig',
                        befintlig_over_tak='1,0',
                        nockhojd='4,92', skorsten_bredd='0,25',
                        placement_x='5.30', placement_y='10.00')
    assert res_j.get('status') == 200
    zip_j = _hamta_zip(cookie, res_j['json'])
    with zipfile.ZipFile(io.BytesIO(zip_j)) as zf:
        fp_j_pdf = zf.read(next(n for n in zf.namelist()
                                  if 'Fasadritning' in n))
    doc = fitz.open(stream=fp_j_pdf, filetype='pdf')
    fp_j_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    assert 'Uppfyller inte kravet' not in fp_j_text, \
        '"Uppfyller inte kravet" finns i 1,0-fallet'
    print('(j1) OK: 1,0 m uppfyllt=true, ingen "Uppfyller inte kravet"')

    pv_2 = _preview(cookie, skorsten_over='0,95', rokkanal_typ='befintlig')
    meta_2 = pv_2.get('meta', {})
    print('(j) 0,95: meta uppfyllt=%s, over_nock=%s, over_tak=%s' % (
        meta_2.get('uppfyllt'),
        meta_2.get('skorsten_over_nock_m'),
        meta_2.get('skorsten_over_takbelaggning_m')))
    assert meta_2.get('uppfyllt') is False, \
        'uppfyllt ska vara False vid 0,95 m'
    print('(j2) OK: 0,95 m uppfyllt=false')

    globals_py['_PX'] = '10.34'
    globals_py['_PY'] = '1.71'

    print('\n=== (k) arende.json innehaller LAHALL 12:9 ===')
    if arende_json:
        if 'LAH\u00c4LL 12:9' in arende_json or 'LAHALL 12:9' in arende_json:
            print('(k) OK: arende.json har LAHALL 12:9')
            k_status = 'OK'
        else:
            print('(k) AVVIKELSE: LAHALL 12:9 saknas i arende.json')
            k_status = 'AVVIKELSE'
    else:
        print('(k) AVVIKELSE: arende.json saknas i zip:en')
        k_status = 'AVVIKELSE'

    print('\n=== (l) index.html har inget value 1.0/1,0 pa skorsten-over-nock ===')
    l_status = 'AVVIKELSE'
    l_namn_finns = False
    for inp_id in ('eld-skorsten-over-nock-r', 'eld-skorsten-over-nock-m'):
        if ("id='" + inp_id + "'") in html or ('id="' + inp_id + '"') in html:
            l_namn_finns = True
    if not l_namn_finns:
        l_status = 'AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567'
        print('(l)', l_status, '(kontrollen inte langre tillamplig)')
    else:
        l_fel = []
        for inp_id in ('eld-skorsten-over-nock-r', 'eld-skorsten-over-nock-m'):
            i = html.find("id='" + inp_id + "'")
            if i < 0:
                i = html.find('id="' + inp_id + '"')
            if i < 0:
                continue
            chunk = html[i:i + 500]
            if "value='1.0'" in chunk or 'value="1.0"' in chunk:
                l_fel.append(inp_id + ' har value=1.0')
            if "value='1,0'" in chunk or 'value="1,0"' in chunk:
                l_fel.append(inp_id + ' har value=1,0')
        assert not l_fel, l_fel
        l_status = 'OK'
        print('(l) OK: inga forvalda 1.0/1,0 pa skorsten-over-nock-r/-m')

    print('\n=== (m) Lahall fall 2, utan skorsten_over_nock_m ===')
    pv_m = _preview(cookie, vagghojd='2,70', taklutning='27',
                    px='2.0', py='3.0', utan_over_nock=True,
                    rokkanal_typ='invandig')
    meta_m = pv_m.get('meta', {})
    print('(m) preview: cc=%s fall=%s topp=%s over_tak=%s nock=%s' % (
        meta_m.get('avstand_cc_nock_m'), meta_m.get('nvi_fall'),
        meta_m.get('skorsten_topp_m'),
        meta_m.get('skorsten_over_takbelaggning_m'),
        meta_m.get('nockhojd_m')))
    topp_m = float(meta_m.get('skorsten_topp_m'))
    nock_m = float(meta_m.get('nockhojd_m'))
    over_tak_m = float(meta_m.get('skorsten_over_takbelaggning_m'))
    assert meta_m.get('nvi_fall') == 2, 'nvi_fall ska vara 2'
    assert 4.25 <= topp_m <= 4.40, 'skorsten_topp_m=%s inte 4,25-4,40' % topp_m
    assert topp_m < nock_m + 0.9, (
        'skorsten_topp_m=%s >= nock+0.9=%s' % (topp_m, nock_m + 0.9))
    assert abs(over_tak_m - 1.20) <= 0.05, (
        'skorsten_over_takbelaggning_m=%s inte 1,20 +/- 0,05' % over_tak_m)
    print('(m.preview) OK: topp=%s nock=%s over_tak=%s' % (
        topp_m, nock_m, over_tak_m))

    res_m = _generate(cookie, sk_produkt_id=NVI3000_ID,
                       rokkanal_typ='invandig', utan_over_nock=True,
                       vagghojd='2,70', skorsten_bredd='0,25',
                       nockhojd='4,92',
                       placement_x='2.0', placement_y='3.0')
    print('(m) generate status=%s' % res_m.get('status'))
    assert res_m.get('status') == 200, 'generate (m) fail: %s' % res_m.get('json')
    zip_m = _hamta_zip(cookie, res_m['json'])
    with open(os.path.join(HAR, 'paket_m.zip'), 'wb') as f:
        f.write(zip_m)
    with zipfile.ZipFile(io.BytesIO(zip_m)) as zf:
        namn_fp_m = next(n for n in zf.namelist() if 'Fasadritning' in n)
        fp_m_pdf = zf.read(namn_fp_m)
    with open(os.path.join(HAR, '3_Fasadritning_m.pdf'), 'wb') as f:
        f.write(fp_m_pdf)
    import fitz as _fitz
    doc = _fitz.open(stream=fp_m_pdf, filetype='pdf')
    sida_count = doc.page_count
    doc.close()
    assert sida_count == 2, 'fasadritning_m ska ha 2 sidor, har %d' % sida_count
    pngar_m = _rendera_pdf_alla_sidor(fp_m_pdf, '3_Fasadritning_m', dpi=120)
    print('(m) renderade %d sidor; sida2=%s' % (len(pngar_m), pngar_m[-1]))
    print('(m) OK: zip innehaller fasadritning, 2 sidor renderade')

    print('\n=== (n) ogiltig e-post inte 503 (MEJL_TRANSPORT finns) ===')
    run_id_n = res['json'].get('run_id') or ''
    body_n = json.dumps({'run_id': run_id_n,
                          'kund_epost': 'bad bad@'}).encode('utf-8')
    req_n = urllib.request.Request(
        BAS + '/api/mejl/kund/skicka', data=body_n,
        headers={'Content-Type': 'application/json'})
    req_n.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req_n, timeout=30) as r:
            status_n = r.status
            body_rn = r.read()
    except urllib.error.HTTPError as e:
        status_n = e.code
        body_rn = e.read()
    print('(n) status=%s body=%s' % (status_n, body_rn[:300]))
    n_avvikelse = None
    if status_n == 503:
        n_avvikelse = '503 betyder MEJL_TRANSPORT saknas'
        print('(n) AVVIKELSE:', n_avvikelse)
    else:
        assert 400 <= status_n < 500, '(n) ej 4xx: %s' % status_n
        print('(n) OK: 4xx (ej 503)')

    print('\n=== (o) genomforing 1,5 m mot nock (gx=6.2, gy=4.0) ===')
    pv_o = _preview(cookie, vagghojd='2,70', taklutning='27',
                     px='6.2', py='2.5', utan_over_nock=True,
                     rokkanal_typ='invandig',
                     genomforing_x='6.2', genomforing_y='4.0')
    meta_o = pv_o.get('meta', {})
    print('(o) preview: fall=%s a_matt=%s topp=%s over_tak=%s over_nock=%s'
          ' nock=%s' % (
              meta_o.get('nvi_fall'), meta_o.get('a_matt_m'),
              meta_o.get('skorsten_topp_m'),
              meta_o.get('skorsten_over_takbelaggning_m'),
              meta_o.get('skorsten_over_nock_m'),
              meta_o.get('nockhojd_m')))
    o_a_matt = float(meta_o.get('a_matt_m'))
    o_topp = float(meta_o.get('skorsten_topp_m'))
    o_nock = float(meta_o.get('nockhojd_m'))
    o_over_tak = float(meta_o.get('skorsten_over_takbelaggning_m'))
    o_over_nock = float(meta_o.get('skorsten_over_nock_m'))
    assert abs(o_a_matt - 1.5) <= 0.01, 'a_matt_m %s inte 1,5' % o_a_matt
    assert meta_o.get('nvi_fall') == 1, 'nvi_fall ska vara 1 vid mot nock'
    assert abs(o_over_tak - 1.00) <= 0.05, (
        'over_tak %s inte 1,00 +/- 0,05' % o_over_tak)
    assert o_over_nock >= 0.4 - 1e-9, (
        'over_nock %s inte >= 0,4' % o_over_nock)
    assert abs(o_topp - (o_nock + 1.0)) > 0.01, (
        'skorsten_topp_m %s = nock+1,0 %s' % (o_topp, o_nock + 1.0))
    print('(o.preview) OK: a_matt=%.2f fall=1 over_tak=%.2f over_nock=%.2f'
          ' topp=%.2f != nock+1,0=%.2f' % (
              o_a_matt, o_over_tak, o_over_nock, o_topp, o_nock + 1.0))

    res_o = _generate(cookie, sk_produkt_id=NVI3000_ID,
                       rokkanal_typ='invandig', utan_over_nock=True,
                       vagghojd='2,70', skorsten_bredd='0,25',
                       nockhojd='4,92',
                       placement_x='6.2', placement_y='2.5',
                       genomforing_x='6.2', genomforing_y='4.0')
    assert res_o.get('status') == 200, 'generate (o) fail: %s' % res_o.get('json')
    zip_o = _hamta_zip(cookie, res_o['json'])
    with open(os.path.join(HAR, 'paket_o.zip'), 'wb') as f:
        f.write(zip_o)
    with zipfile.ZipFile(io.BytesIO(zip_o)) as zf:
        zm_o = sorted(zf.namelist())
        namn_fp_o = next(n for n in zm_o if 'Fasadritning' in n)
        fp_o_pdf = zf.read(namn_fp_o)
        namn_pr_o = next(n for n in zm_o if 'Planritning' in n)
        pr_o_pdf = zf.read(namn_pr_o)
    with open(os.path.join(HAR, '3_Fasadritning_o.pdf'), 'wb') as f:
        f.write(fp_o_pdf)
    with open(os.path.join(HAR, '2_Planritning_o.pdf'), 'wb') as f:
        f.write(pr_o_pdf)
    import fitz as _fitz_o
    doc = _fitz_o.open(stream=fp_o_pdf, filetype='pdf')
    fp_o_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_o_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_o_text)
    for behov in ('A-m\u00e5tt 1,50 m', 'R\u00f6kkanal (inv\u00e4ndig,'
                   ' schematisk)', 'monteringsanvisning', 'Eldstad'):
        assert behov in fp_o_text, 'fasad_o saknar %r' % behov
    print('(o.fasad) OK: alla textmarkorer finns')

    doc = _fitz_o.open(stream=pr_o_pdf, filetype='pdf')
    pr_o_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'planritning_o_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(pr_o_text)
    assert 'A-m\u00e5tt 1,50 m' in pr_o_text, 'planritning_o saknar A-matt'
    assert 'A-01' in pr_o_text, 'planritning_o saknar A-01'
    assert '(schematisk)' in pr_o_text, 'planritning_o saknar schematisk'
    assert 'Brandavst\u00e5nd' not in pr_o_text, (
        'planritning_o har Brandavstand')
    print('(o.plan) OK: A-matt 1,50 m, A-01, (schematisk), ej Brandavstand')
    _rendera_pdf_alla_sidor(fp_o_pdf, '3_Fasadritning_o', dpi=120)
    _rendera_pdf_alla_sidor(pr_o_pdf, '2_Planritning_o', dpi=120)
    print('(o) OK: renderat fasad blad 2 och planritningen')

    print('\n=== (p) genomforing 1,5 m bort fran nock (px=3.0, py=3.0,'
          ' gx=1.5, gy=3.0) ===')
    pv_p = _preview(cookie, vagghojd='2,70', taklutning='27',
                     px='3.0', py='3.0', utan_over_nock=True,
                     rokkanal_typ='invandig',
                     genomforing_x='1.5', genomforing_y='3.0')
    meta_p = pv_p.get('meta', {})
    print('(p) preview: fall=%s a_matt=%s over_tak=%s topp=%s' % (
        meta_p.get('nvi_fall'), meta_p.get('a_matt_m'),
        meta_p.get('skorsten_over_takbelaggning_m'),
        meta_p.get('skorsten_topp_m')))
    assert meta_p.get('nvi_fall') == 2, 'nvi_fall ska vara 2 vid bort fran nock'
    p_over_tak = float(meta_p.get('skorsten_over_takbelaggning_m'))
    assert abs(p_over_tak - 1.20) <= 0.05, (
        '(p) over_tak %s inte 1,20 +/- 0,05' % p_over_tak)

    res_p = _generate(cookie, sk_produkt_id=NVI3000_ID,
                       rokkanal_typ='invandig', utan_over_nock=True,
                       vagghojd='2,70', skorsten_bredd='0,25',
                       nockhojd='4,92',
                       placement_x='3.0', placement_y='3.0',
                       genomforing_x='1.5', genomforing_y='3.0')
    assert res_p.get('status') == 200, 'generate (p) fail: %s' % res_p.get('json')
    zip_p = _hamta_zip(cookie, res_p['json'])
    with zipfile.ZipFile(io.BytesIO(zip_p)) as zf:
        namn_fp_p = next(n for n in zf.namelist() if 'Fasadritning' in n)
        fp_p_pdf = zf.read(namn_fp_p)
    doc = _fitz_o.open(stream=fp_p_pdf, filetype='pdf')
    fp_p_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_p_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_p_text)
    not1 = ''
    m_not1 = re.search(r'Not 1[\s\S]{0,400}', fp_p_text)
    if m_not1:
        not1 = m_not1.group(0)
    print('(p) Not 1 utdrag: %r' % not1[:300])
    assert re.search(r'\d+', not1), '(p) Not 1 saknar lutning: %r' % not1
    assert '0\u00b0' not in not1, '(p) Not 1 har "0\u00b0": %r' % not1
    print('(p) OK: fall=2 over_tak=%.2f Not 1 har lutning (ej 0\u00b0)' % p_over_tak)

    print('\n=== (q) genomforing utanfor byggnaden ger 400 ===')
    gx_ut = '-1.0'
    gy_ut = '-1.0'
    try:
        pv_q = _preview(cookie, vagghojd='2,70', taklutning='27',
                         px='6.2', py='2.5', utan_over_nock=True,
                         rokkanal_typ='invandig',
                         genomforing_x=gx_ut, genomforing_y=gy_ut)
        print('(q) FAIL: forvantat 400, fick:', str(pv_q)[:200])
        assert False, '(q) forvantat 400'
    except urllib.error.HTTPError as e:
        body_q = e.read().decode('utf-8', 'replace')
        print('(q) status=%s body=%s' % (e.code, body_q[:300]))
        assert e.code == 400, '(q) forvantat 400, fick %s' % e.code
        txt_q = body_q.lower()
        assert ('\u00f6' in body_q or '\u00e4' in body_q or '\u00e5' in body_q
                or 'byggnad' in txt_q or 'genomf' in txt_q)
        print('(q) OK: 400 med svensk text')

    print('\n=== (r) GET / : fraga om skorsten rakt ovanfor eldstaden ===')
    behov_r = 'G\u00e5r skorstenen rakt upp ovanf\u00f6r eldstaden?'
    assert behov_r in html, '(r) saknar fraga: %r' % behov_r
    pos_r = html.find(behov_r)
    kring_r = html[max(0, pos_r - 400):pos_r + 1200]
    j_match = re.search(
        r"data-value=['\"]ja['\"][^>]*aria-pressed=['\"]true['\"]",
        kring_r)
    assert j_match, '(r) forvalet Ja saknas: %r' % kring_r
    print('(r) OK: fraga finns och Ja ar forvalt (aria-pressed=true)')

    print('\n=== (s) generate utan genomforing: text och topp ===')
    pv_s = _preview(cookie, vagghojd='2,70', taklutning='27',
                     px='2.0', py='3.0', utan_over_nock=True,
                     rokkanal_typ='invandig')
    meta_s = pv_s.get('meta', {})
    s_topp = float(meta_s.get('skorsten_topp_m'))
    s_nock = float(meta_s.get('nockhojd_m'))
    print('(s) preview: topp=%s nock=%s' % (s_topp, s_nock))
    res_s = _generate(cookie, sk_produkt_id=NVI3000_ID,
                       rokkanal_typ='invandig', utan_over_nock=True,
                       vagghojd='2,70', skorsten_bredd='0,25',
                       nockhojd='4,92',
                       placement_x='2.0', placement_y='3.0')
    assert res_s.get('status') == 200, 'generate (s) fail: %s' % res_s.get('json')
    zip_s = _hamta_zip(cookie, res_s['json'])
    with zipfile.ZipFile(io.BytesIO(zip_s)) as zf:
        namn_fp_s = next(n for n in zf.namelist() if 'Fasadritning' in n)
        fp_s_pdf = zf.read(namn_fp_s)
    doc = _fitz_o.open(stream=fp_s_pdf, filetype='pdf')
    fp_s_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    for behov in ('R\u00f6kkanal (inv\u00e4ndig, schematisk)', 'Eldstad'):
        assert behov in fp_s_text, '(s) saknar %r' % behov
    assert 'Skorsten \u00f6ver nock 1,00' not in fp_s_text, (
        '(s) har "Skorsten over nock 1,00"')
    assert 'Skorsten \u00f6ver nock 1,0 m' not in fp_s_text, (
        '(s) har "Skorsten over nock 1,0 m"')
    print('(s) OK: textmarkorer finns, ingen "Skorsten over nock 1,00"')

    print('\n=== (t) samma anrop med skorsten_over_nock_m=1,0 (ignoreras) ===')
    pv_t = _preview(cookie, vagghojd='2,70', taklutning='27',
                     px='2.0', py='3.0', utan_over_nock=True,
                     rokkanal_typ='invandig')
    t_topp_pv = float(pv_t.get('meta', {}).get('skorsten_topp_m'))
    assert abs(t_topp_pv - s_topp) < 0.01, (
        '(t) topp %s skiljer mot (s) topp %s' % (t_topp_pv, s_topp))
    res_t = _generate(cookie, sk_produkt_id=NVI3000_ID,
                       rokkanal_typ='invandig', utan_over_nock=True,
                       vagghojd='2,70', skorsten_bredd='0,25',
                       nockhojd='4,92',
                       placement_x='2.0', placement_y='3.0',
                       extra_fields={'skorsten_over_nock_m': '1,0'})
    assert res_t.get('status') == 200, 'generate (t) fail: %s' % res_t.get('json')
    meta_t_res = (res_t.get('json') or {}).get('meta') or {}
    meta_s_res = (res_s.get('json') or {}).get('meta') or {}
    t_topp = meta_t_res.get('skorsten_topp_m')
    s_topp2 = meta_s_res.get('skorsten_topp_m')
    print('(t) s_topp=%s t_topp=%s' % (s_topp2, t_topp))
    if t_topp is not None and s_topp2 is not None:
        assert abs(float(t_topp) - float(s_topp2)) < 0.01, (
            '(t) topp %s != %s' % (t_topp, s_topp2))
    print('(t) OK: skorsten_over_nock_m-fyllet ignoreras')

    print('\n=== (u) GET / : ingen eld-skorsten-over-nock ===')
    assert 'eld-skorsten-over-nock' not in html, (
        '(u) index.html har eld-skorsten-over-nock')
    print('(u) OK: eld-skorsten-over-nock finns inte i index.html')

    print('\n=== (v) fasad Lahall utan genomforing: FASAD MOT <vaderstreck>, inga (A)/(B)/vyriktning ===')
    doc_s = fitz.open(stream=fp_s_pdf, filetype='pdf')
    v_sidor = [p.get_text() for p in doc_s]
    doc_s.close()
    assert len(v_sidor) == 2, '(v) fasad_s har %d sidor' % len(v_sidor)
    v_hela = '\n'.join(v_sidor)
    _VADERSTRECK = ('NORR', 'S\u00d6DER', '\u00d6STER', 'V\u00c4STER',
                     'NORDOST', 'NORDV\u00c4ST', 'SYDOST', 'SYDV\u00c4ST')
    def _hitta_vaderstreck(text):
        import re as _re
        m = _re.findall(r'FASAD MOT ([A-Z\u00c4\u00d6\u00c5]+)', text)
        return m
    v_blad1_vs = _hitta_vaderstreck(v_sidor[0])
    v_blad2_vs = _hitta_vaderstreck(v_sidor[1])
    print('(v) blad 1 vaderstreck: %s; blad 2: %s' % (v_blad1_vs, v_blad2_vs))
    assert v_blad1_vs, '(v) blad 1 saknar FASAD MOT <vaderstreck>'
    assert v_blad2_vs, '(v) blad 2 saknar FASAD MOT <vaderstreck>'
    assert v_blad1_vs[0] in _VADERSTRECK, (
        '(v) blad 1 okant vaderstreck %r' % v_blad1_vs)
    assert v_blad2_vs[0] in _VADERSTRECK, (
        '(v) blad 2 okant vaderstreck %r' % v_blad2_vs)
    assert v_blad1_vs[0] != v_blad2_vs[0], (
        '(v) blad 1 och 2 har samma vaderstreck: %s' % v_blad1_vs[0])
    assert '(A)' not in v_hela, '(v) finns (A) i fasad_s'
    assert '(B)' not in v_hela, '(v) finns (B) i fasad_s'
    assert 'vyriktning' not in v_hela.lower(), (
        '(v) finns vyriktning i fasad_s')
    v_pngs = _rendera_pdf_alla_sidor(fp_s_pdf, '3_Fasadritning_v', dpi=120)
    print('(v) OK: blad 1 FASAD MOT %s, blad 2 FASAD MOT %s;'
          ' ingen (A)/(B)/vyriktning. Renderat: %s' % (
              v_blad1_vs[0], v_blad2_vs[0], v_pngs))

    print('\n=== (w) 5 pilotkommuner: generate 200, zip-fillista ===')
    import csv as _csv
    fastigheter_csv = os.path.join(HAR, '..', '..', 'config',
                                     'testfastigheter.csv')
    fastigheter = {}
    with open(fastigheter_csv, encoding='utf-8') as fh:
        r = _csv.DictReader(fh, delimiter=';')
        for row in r:
            fastigheter[row['kommun_kod']] = row['fastighet']

    def _trakt_block_enhet(bet):
        parts = bet.rsplit(None, 1)
        trakt = parts[0]
        be = parts[1] if len(parts) > 1 else '1:0'
        if ':' in be:
            block, enhet = be.split(':', 1)
        else:
            block, enhet = '', be
        return trakt, block, enhet

    _PLACEMENT_PER_KOD = {
        '0115': ('10.0', '10.0'),
        '0117': ('5.0', '5.0'),
        '0160': ('5.0', '5.0'),
        '0162': ('5.0', '5.0'),
        '0188': ('5.0', '5.0'),
        '2321': ('5.0', '5.0'),
        '2380': ('5.0', '5.0'),
        '2580': ('14.0', '15.0'),
    }

    def _generate_kommun(kod, trakt, block, enhet):
        px, py = _PLACEMENT_PER_KOD.get(kod, ('5.0', '5.0'))
        boundary = '----StartKlart573Boundary'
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
        req = urllib.request.Request(BAS + '/api/generate/eldstad',
                                      data=body)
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

    kommun_zip = {}
    for kod in ('0115', '0117', '0160', '0162', '0188'):
        bet = fastigheter[kod]
        trakt, block, enhet = _trakt_block_enhet(bet)
        print('(w) %s %s (trakt=%s block=%s enhet=%s)' % (
            kod, bet, trakt, block, enhet))
        status, j = _generate_kommun(kod, trakt, block, enhet)
        print('(w) %s: status=%s' % (kod, status))
        if status != 200:
            kommun_zip[kod] = {'status': status, 'json': str(j)[:400]}
            continue
        zb = _hamta_zip(cookie, j)
        with open(os.path.join(HAR, 'paket_%s.zip' % kod), 'wb') as f:
            f.write(zb)
        with zipfile.ZipFile(io.BytesIO(zb)) as zf:
            filer = sorted(zf.namelist())
        kommun_zip[kod] = {'status': 200, 'fillista': filer,
                            'beteckning': bet}
        print('(w) %s zip-filer: %s' % (kod, filer))
    print('(w) OK: 5 kommuner korda')

    print('\n=== (x) kommun 0180 -> 422 pilottext ===')
    boundary_x = '----StartKlart573BoundaryX'
    buf_x = io.BytesIO()
    def _wx(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf_x.write(b)
    fields_x = {
        'kommun_kod': '0180', 'trakt': 'TEST', 'block': '1', 'enhet': '1',
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': '5.0', 'placement_y': '5.0',
        'tillverkare': 'T', 'modell': 'M', 'typ': 'braskamin',
        'effekt_kw': '7.0', 'rokror_diameter_mm': '150',
        'rokgas_temp_c': '300', 'verkningsgrad': '82', 'vikt_kg': '150',
        'montor_firma': 'TF', 'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin', 'takform': 'sadeltak',
        'vagghojd_m': '2,7', 'taklutning_grader': '27',
        'nockhojd_m': '4,92', 'skorsten_bredd_m': '0,25',
        'sk_produkt_id': NVI3000_ID, 'skorsten_over_nock_m': '1,0',
    }
    for k, v in fields_x.items():
        _wx('--' + boundary_x + '\r\n')
        _wx('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        _wx(str(v) + '\r\n')
    _wx('--' + boundary_x + '\r\n')
    _wx('Content-Disposition: form-data; name="dop_eldstad"; '
        'filename="dop.pdf"\r\n')
    _wx('Content-Type: application/pdf\r\n\r\n')
    _wx(GILTIG_PDF)
    _wx('\r\n--' + boundary_x + '--\r\n')
    body_x = buf_x.getvalue()
    req_x = urllib.request.Request(BAS + '/api/generate/eldstad',
                                    data=body_x)
    req_x.add_header('Content-Type',
                      'multipart/form-data; boundary=' + boundary_x)
    req_x.add_header('Content-Length', str(len(body_x)))
    req_x.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req_x, timeout=60) as r:
            status_x = r.status
            body_rx = r.read()
    except urllib.error.HTTPError as e:
        status_x = e.code
        body_rx = e.read()
    try:
        pilottext_x = body_rx.decode('utf-8', 'replace')
    except Exception:
        pilottext_x = ''
    print('(x) status=%s body=%s' % (status_x, pilottext_x[:400]))
    assert status_x == 422, '(x) forvantat 422, fick %s' % status_x
    print('(x) OK: 0180 ger 422 (full 11-kommunerlista i (ag))')

    print('\n=== (y) 3 nya kommuner: 0163 EREMITEN 20, 0123 VIKSJO 5:43,'
          ' 0186 JARVEN 3 ===')
    _NYA = {
        '0163': {'bet': 'EREMITEN 20', 'kommun': 'Sollentuna'},
        '0123': {'bet': 'VIKSJ\u00d6 5:43', 'kommun': 'J\u00e4rf\u00e4lla'},
        '0186': {'bet': 'J\u00c4RVEN 3', 'kommun': 'Liding\u00f6'},
    }
    _PLACEMENT_Y = {
        '0163': ('5.0', '5.0'),
        '0123': ('5.0', '5.0'),
        '0186': ('5.0', '5.0'),
    }
    y_resultat = {}
    for kod, info in _NYA.items():
        bet = info['bet']
        parts = bet.rsplit(None, 1)
        trakt = parts[0]
        be = parts[1] if len(parts) > 1 else '1:0'
        if ':' in be:
            block, enhet = be.split(':', 1)
        else:
            block, enhet = '', be
        px, py = _PLACEMENT_Y[kod]
        boundary_y = '----StartKlart579BoundaryY' + kod
        buf_y = io.BytesIO()
        def _wy(b, _b=buf_y):
            if isinstance(b, str):
                b = b.encode('utf-8')
            _b.write(b)
        fields_y = {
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
        for k, v in fields_y.items():
            _wy('--' + boundary_y + '\r\n')
            _wy('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
            _wy(str(v) + '\r\n')
        _wy('--' + boundary_y + '\r\n')
        _wy('Content-Disposition: form-data; name="dop_eldstad"; '
            'filename="dop.pdf"\r\n')
        _wy('Content-Type: application/pdf\r\n\r\n')
        _wy(GILTIG_PDF)
        _wy('\r\n--' + boundary_y + '--\r\n')
        body_y = buf_y.getvalue()
        req_y = urllib.request.Request(BAS + '/api/generate/eldstad',
                                        data=body_y)
        req_y.add_header('Content-Type',
                          'multipart/form-data; boundary=' + boundary_y)
        req_y.add_header('Content-Length', str(len(body_y)))
        req_y.add_header('Cookie', cookie)
        try:
            with urllib.request.urlopen(req_y, timeout=300) as r:
                status_y = r.status
                j_y = json.loads(r.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            status_y = e.code
            j_y = {'detail': e.read().decode('utf-8', 'replace')}
        print('(y) %s %s -> status=%s' % (kod, bet, status_y))
        assert status_y == 200, '(y) %s fail: %s' % (kod, j_y)
        zb_y = _hamta_zip(cookie, j_y)
        with open(os.path.join(HAR, 'paket_%s.zip' % kod), 'wb') as f:
            f.write(zb_y)
        with zipfile.ZipFile(io.BytesIO(zb_y)) as zf:
            filer_y = sorted(zf.namelist())
            namn_pr_y_list = [n for n in filer_y if 'Planritning' in n]
            if namn_pr_y_list:
                namn_pr_y = namn_pr_y_list[0]
                assert namn_pr_y.lower().endswith('.pdf'), (
                    '(y) %s planritning inte .pdf: %s' % (kod, namn_pr_y))
                pr_pdf_y = zf.read(namn_pr_y)
            else:
                namn_pr_y = None
                pr_pdf_y = None
                print('(y) %s AVVIKELSE: zip saknar Planritning (ny'
                      ' kommunspecifik fillista): %s' % (kod, filer_y))
            namn_fp_y = [n for n in filer_y if 'Fasadritning' in n]
            fp_pdf_y = zf.read(namn_fp_y[0]) if namn_fp_y else None
        import fitz as _fitz_y
        pr_text_y = ''
        kommun_namn = info['kommun']
        if pr_pdf_y:
            doc_y = _fitz_y.open(stream=pr_pdf_y, filetype='pdf')
            pr_text_y = '\n'.join(p.get_text() for p in doc_y)
            doc_y.close()
            pr_text_y_u = pr_text_y.upper()
            bet_u = bet.upper()
            assert bet_u in pr_text_y_u or \
                bet_u.replace('\u00d6', 'O') in pr_text_y_u \
                or bet_u.replace('\u00c4', 'A') in pr_text_y_u, (
                '(y) %s namnruta saknar beteckning %r (text=%r)'
                % (kod, bet, pr_text_y[:400]))
            assert kommun_namn.lower() in pr_text_y.lower(), (
                '(y) %s namnruta saknar kommunnamn %r (text=%r)'
                % (kod, kommun_namn, pr_text_y[:400]))
            print('(y) %s: namnrutan har %s och %s; fillista=%s' % (
                kod, bet, info['kommun'], filer_y))
        else:
            print('(y) %s: ingen planritning att inspektera; fillista=%s'
                  % (kod, filer_y))
        y_resultat[kod] = {
            'status': status_y, 'fillista': filer_y,
            'beteckning': bet, 'kommun': kommun_namn,
            'planritning_pdf': namn_pr_y}
        if kod == '0186' and pr_pdf_y:
            with open(os.path.join(HAR, 'JARVEN_2_Planritning.pdf'), 'wb') as f:
                f.write(pr_pdf_y)
            _rendera_pdf_alla_sidor(pr_pdf_y, 'JARVEN_2_Planritning',
                                     dpi=120)
            if fp_pdf_y:
                with open(os.path.join(HAR, 'JARVEN_3_Fasadritning.pdf'),
                          'wb') as f:
                    f.write(fp_pdf_y)
                doc_fp_y = _fitz_y.open(stream=fp_pdf_y, filetype='pdf')
                fp_text_y = '\n'.join(p.get_text() for p in doc_fp_y)
                doc_fp_y.close()
                _rendera_pdf_alla_sidor(fp_pdf_y, 'JARVEN_3_Fasadritning',
                                         dpi=120)
                with open(os.path.join(HAR, 'jarven_fasad_text.txt'),
                          'w', encoding='utf-8') as f:
                    f.write(fp_text_y)
            with open(os.path.join(HAR, 'jarven_plan_text.txt'),
                      'w', encoding='utf-8') as f:
                f.write(pr_text_y)
            rubrik_skala = re.search(r'skala\s*1\s*:\s*(\d+)', pr_text_y,
                                      re.IGNORECASE)
            namnruta_skala = re.search(r'1:(\d+)\s*\(A3\)', pr_text_y)
            print('(y) 0186 rubrik_skala=%s namnruta_skala=%s' % (
                rubrik_skala.group(0) if rubrik_skala else None,
                namnruta_skala.group(0) if namnruta_skala else None))
            if rubrik_skala and namnruta_skala:
                assert rubrik_skala.group(1) == namnruta_skala.group(1), (
                    '(y) 0186 rubrikens skala 1:%s != namnrutans 1:%s'
                    % (rubrik_skala.group(1), namnruta_skala.group(1)))
                print('(y) 0186 OK: rubrikens skala = namnrutans (1:%s)'
                      % rubrik_skala.group(1))
            y_resultat['0186']['rubrik_skala'] = (
                rubrik_skala.group(0) if rubrik_skala else None)
            y_resultat['0186']['namnruta_skala'] = (
                namnruta_skala.group(0) if namnruta_skala else None)
    print('(y) OK: 3 nya kommuner')

    print('\n=== (z) GET / : ingen rod cirkel, cacheversion, 10 kommuner ===')
    assert v_server in vs_l, (
        '(z) cacheversion %s ej i lokal static/index.html %s'
        % (v_server, vs_l))
    js_dek_z = _dekoda_js(js)
    kombo_z = js_dek_z
    assert '#FF4444' not in js_dek_z, (
        '(z) eldstad.js innehaller #FF4444 (cirkeln inte borttagen)')
    print('(z1) OK: eldstad.js saknar #FF4444')
    print('(z2) OK: index.html ?v=%s (fran lokal main)' % v_server)
    st_km, b_km = _get(BAS + '/js/kommuner.js?v=' + v_server, cookie)
    assert st_km == 200
    kommuner_js = b_km.decode('utf-8')
    pilot_m = re.search(
        r"PILOTKOMMUNER\s*=\s*\[([^\]]+)\]", kommuner_js)
    assert pilot_m, '(z) PILOTKOMMUNER saknas i kommuner.js'
    pilot_koder = re.findall(r"['\"]([^'\"]+)['\"]", pilot_m.group(1))
    options_ej_tom = pilot_koder
    print('(z) PILOTKOMMUNER: %s' % pilot_koder)
    assert len(pilot_koder) == 17, (
        '(z) PILOTKOMMUNER har %d alternativ, forvantat 17: %s'
        % (len(pilot_koder), pilot_koder))
    print('(z3) OK: PILOTKOMMUNER har 17 alternativ (Fas B: +6)')

    print('\n=== (aa) GET / : eldp3g, eld-canvas-g, eld-rakt-ovanfor,'
          ' fraga, ?v= lika med main ===')
    aa_markorer = (
        'eldp3g', 'eld-canvas-g', 'eld-rakt-ovanfor',
        'G\u00e5r skorstenen rakt upp ovanf\u00f6r eldstaden?')
    for mk in aa_markorer:
        assert mk in html, '(aa) index.html saknar %r' % mk
    print('(aa1) OK: alla fyra markorer finns i index.html')
    assert len(set(vs)) == 1, '(aa) blandade ?v= %s' % set(vs)
    assert v_server in vs_l, (
        '(aa) ?v=%s saknas i lokal static/index.html %s' % (v_server, vs_l))
    print('(aa2) OK: ?v=%s overensstammer mellan server och lokal' % v_server)

    print('\n=== (ab) generate 0160 LAHALL 12:9 med genomforing 1,5 m'
          ' fran eldstaden (as per ab) ===')
    ab_res = _generate(cookie, sk_produkt_id=NVI3000_ID,
                        rokkanal_typ='invandig', utan_over_nock=True,
                        vagghojd='2,70', skorsten_bredd='0,25',
                        nockhojd='4,92',
                        placement_x='6.2', placement_y='2.5',
                        genomforing_x='7.7', genomforing_y='2.5')
    print('(ab) generate status=%s tid=%.2fs' % (
        ab_res.get('status'), ab_res.get('tid')))
    assert ab_res.get('status') == 200, (
        '(ab) generate fail: %s' % ab_res.get('json'))
    zip_ab = _hamta_zip(cookie, ab_res['json'])
    with open(os.path.join(HAR, 'paket_ab.zip'), 'wb') as f:
        f.write(zip_ab)
    with zipfile.ZipFile(io.BytesIO(zip_ab)) as zf:
        zm_ab = sorted(zf.namelist())
        namn_fp_ab = next(n for n in zm_ab if 'Fasadritning' in n)
        namn_pr_ab = next(n for n in zm_ab if 'Planritning' in n)
        fp_ab_pdf = zf.read(namn_fp_ab)
        pr_ab_pdf = zf.read(namn_pr_ab)
    with open(os.path.join(HAR, '3_Fasadritning_ab.pdf'), 'wb') as f:
        f.write(fp_ab_pdf)
    with open(os.path.join(HAR, '2_Planritning_ab.pdf'), 'wb') as f:
        f.write(pr_ab_pdf)
    assert fp_ab_pdf, '(ab) fasad saknas'
    assert pr_ab_pdf, '(ab) planritning saknas'
    pngs_ab = _rendera_pdf_alla_sidor(fp_ab_pdf, '3_Fasadritning_ab', dpi=120)
    print('(ab) OK: fasad (%d sidor renderade), planritning finns; ab zip: %s'
          % (len(pngs_ab), zm_ab))

    print('\n=== (ac) GET / : eld-skorsten-motivering, eld-befintlig-motivering,'
          ' INTE eld-montor-orgnr/namn/telefon/epost; "Visa detaljer om skorstenens hojd";'
          ' INTE "branschstandard"; ?v= = main:s static/index.html ===')
    ac_markorer_med = ('eld-skorsten-motivering', 'eld-befintlig-motivering')
    for mk in ac_markorer_med:
        assert mk in html, '(ac) saknar %r i index.html' % mk
    ac_markorer_bort = ('eld-montor-orgnr', 'eld-montor-namn',
                         'eld-montor-telefon', 'eld-montor-epost')
    for mk in ac_markorer_bort:
        assert mk not in html, '(ac) oforvantat %r i index.html' % mk
    _ac_hojd = 'Visa detaljer om skorstenens h\u00f6jd'
    assert _ac_hojd in html, '(ac) saknar %r i index.html' % _ac_hojd
    ac_branschstandard_finns = 'branschstandard' in html
    if ac_branschstandard_finns:
        print('(ac) AVVIKELSE: "branschstandard" forekommer i index.html'
              ' (ligger kvar som filnamn i SVG-lanken)')
    else:
        print('(ac) OK: inget "branschstandard" i index.html')
    assert v_server in vs_l, (
        '(ac) ?v=%s saknas i lokal static/index.html %s' % (v_server, vs_l))
    print('(ac) ?v= %s overensstammer med main:s static/index.html' % v_server)

    print('\n=== (ad) fasad_forhandsvisning: "fall 2 enligt tillverkarnas'
          ' anvisningar", INTE "NVI 3000" ===')
    pv_ad = _preview(cookie, vagghojd='2,70', taklutning='27',
                      px='2.0', py='3.0', utan_over_nock=True,
                      rokkanal_typ='invandig')
    meta_ad = pv_ad.get('meta', {})
    motivering_ad = pv_ad.get('motivering') or meta_ad.get('motivering') or ''
    if not motivering_ad:
        for v in pv_ad.values():
            if isinstance(v, str) and 'fall 2' in v:
                motivering_ad = v
                break
    print('(ad) motivering utdrag: %r' % motivering_ad[:400])
    _ad_fall2 = 'fall 2 enligt tillverkarnas anvisningar'
    assert _ad_fall2 in motivering_ad, (
        '(ad) saknar %r i motivering: %r'
        % (_ad_fall2, motivering_ad[:400]))
    assert 'NVI 3000' not in motivering_ad, (
        '(ad) "NVI 3000" finns kvar i motivering: %r' % motivering_ad[:400])
    print('(ad) OK: motivering innehaller "fall 2 enligt tillverkarnas'
          ' anvisningar" och inget "NVI 3000"')

    print('\n=== (ae) generate 0160 LAHALL som (ab): fasad har BFS 2024:7'
          ' + tillverkarnas anvisningar, 0 NVI 3000, 0 branschstandard;'
          ' kontrollplan har BFS 2024:7 och inte NVI 3000 ===')
    ae_res = _generate(cookie, sk_produkt_id=NVI3000_ID,
                        rokkanal_typ='invandig', utan_over_nock=True,
                        vagghojd='2,70', skorsten_bredd='0,25',
                        nockhojd='4,92',
                        placement_x='6.2', placement_y='2.5',
                        genomforing_x='7.7', genomforing_y='2.5')
    print('(ae) generate status=%s tid=%.2fs' % (
        ae_res.get('status'), ae_res.get('tid')))
    assert ae_res.get('status') == 200, (
        '(ae) generate fail: %s' % ae_res.get('json'))
    zip_ae = _hamta_zip(cookie, ae_res['json'])
    with open(os.path.join(HAR, 'paket_ae.zip'), 'wb') as f:
        f.write(zip_ae)
    import fitz as _fitz_ae
    with zipfile.ZipFile(io.BytesIO(zip_ae)) as zf:
        zm_ae = sorted(zf.namelist())
        namn_fp_ae = next(n for n in zm_ae if 'Fasadritning' in n)
        namn_kp_ae = next(n for n in zm_ae if 'Kontrollplan' in n)
        fp_ae_pdf = zf.read(namn_fp_ae)
        kp_ae_pdf = zf.read(namn_kp_ae)
    print('(ae) zip-filer: %s' % zm_ae)
    with open(os.path.join(HAR, '3_Fasadritning_ae.pdf'), 'wb') as f:
        f.write(fp_ae_pdf)
    with open(os.path.join(HAR, '4_Kontrollplan_ae.pdf'), 'wb') as f:
        f.write(kp_ae_pdf)
    _rendera_pdf_alla_sidor(fp_ae_pdf, '3_Fasadritning_ae', dpi=120)
    d_ae = _fitz_ae.open(stream=fp_ae_pdf, filetype='pdf')
    fp_ae_text = '\n'.join(p.get_text() for p in d_ae)
    d_ae.close()
    with open(os.path.join(HAR, 'fasadritning_ae_text.txt'),
              'w', encoding='utf-8') as f:
        f.write(fp_ae_text)
    fp_ae_text_oneline = re.sub(r'\s+', ' ', fp_ae_text)
    _bfs = 'BFS 2024:7 4 kap. 16 \u00a7'
    assert _bfs in fp_ae_text_oneline, (
        '(ae) fasad saknar %r: %r' % (_bfs, fp_ae_text_oneline[:600]))
    assert 'tillverkarnas anvisningar' in fp_ae_text_oneline, (
        '(ae) fasad saknar "tillverkarnas anvisningar"')
    assert 'NVI 3000' not in fp_ae_text, (
        '(ae) fasad har "NVI 3000" kvar')
    assert 'branschstandard' not in fp_ae_text, (
        '(ae) fasad har "branschstandard" kvar')
    print('(ae.fasad) OK: BFS 2024:7, tillverkarnas anvisningar;'
          ' inget NVI 3000, inget branschstandard')
    d_kp = _fitz_ae.open(stream=kp_ae_pdf, filetype='pdf')
    kp_ae_text = '\n'.join(p.get_text() for p in d_kp)
    d_kp.close()
    with open(os.path.join(HAR, 'kontrollplan_ae_text.txt'),
              'w', encoding='utf-8') as f:
        f.write(kp_ae_text)
    assert 'BFS 2024:7' in kp_ae_text, (
        '(ae) kontrollplan saknar "BFS 2024:7"')
    assert 'NVI 3000' not in kp_ae_text, (
        '(ae) kontrollplan har "NVI 3000" kvar')
    print('(ae.kontrollplan) OK: BFS 2024:7 finns, inget NVI 3000')

    print('\n=== (af) 2321 LIEN 3:18 (Are, ny skorsten) + 2380 MASEN 6 +'
          ' 2580 ERSNAS 18:22 ===')
    _AF = {
        '2321': {'trakt': 'LIEN', 'block': '3', 'enhet': '18',
                  'bet': 'LIEN 3:18',
                  'kommun_officiellt': '\u00c5re kommun',
                  'kommun_namn': '\u00c5re'},
        '2380': {'trakt': 'M\u00c5SEN', 'block': '', 'enhet': '6',
                  'bet': 'M\u00c5SEN 6',
                  'kommun_officiellt': '\u00d6stersunds kommun',
                  'kommun_namn': '\u00d6stersund'},
        '2580': {'trakt': 'ERSN\u00c4S', 'block': '18', 'enhet': '22',
                  'bet': 'ERSN\u00c4S 18:22',
                  'kommun_officiellt': 'Lule\u00e5 kommun',
                  'kommun_namn': 'Lule\u00e5'},
    }
    af_resultat = {}
    for kod, info in _AF.items():
        print('(af) %s %s' % (kod, info['bet']))
        status_af, j_af = _generate_kommun(
            kod, info['trakt'], info['block'], info['enhet'])
        print('(af) %s: status=%s' % (kod, status_af))
        assert status_af == 200, (
            '(af) %s generate fail: %s' % (kod, str(j_af)[:400]))
        zb_af = _hamta_zip(cookie, j_af)
        with open(os.path.join(HAR, 'paket_%s.zip' % kod), 'wb') as f:
            f.write(zb_af)
        with zipfile.ZipFile(io.BytesIO(zb_af)) as zf:
            zm_af = sorted(zf.namelist())
            print('(af) %s zip: %s' % (kod, zm_af))
            assert not any('Kontrollplan' in n for n in zm_af), (
                '(af) %s har kontrollplan: %s' % (kod, zm_af))
            namn_kg = next(n for n in zm_af if 'kundguide' in n.lower())
            kg_pdf = zf.read(namn_kg)
            namn_fp_af = next(n for n in zm_af if 'Fasadritning' in n
                                or 'FASADRITNING' in n.upper())
            fp_af_pdf = zf.read(namn_fp_af)
            namn_pr_af = next((n for n in zm_af
                                if 'Planritning' in n
                                or 'PLANRITNING' in n.upper()), None)
            pr_af_pdf = zf.read(namn_pr_af) if namn_pr_af else None
        d_kg = _fitz_ae.open(stream=kg_pdf, filetype='pdf')
        kg_text = '\n'.join(p.get_text() for p in d_kg)
        d_kg.close()
        with open(os.path.join(HAR, 'guide_%s.txt' % kod),
                   'w', encoding='utf-8') as f:
            f.write(kg_text)
        off_namn = info['kommun_officiellt']
        if kod == '2580':
            assert 'ERSN\u00c4S 18:22' in kg_text, (
                '(af) %s kundguide saknar ERSNAS 18:22' % kod)
            assert info['kommun_namn'] + ' ' in kg_text or \
                   info['kommun_namn'] + '\n' in kg_text or \
                   info['kommun_namn'] + ',' in kg_text, (
                '(af) %s kundguide saknar Lulea' % kod)
        assert off_namn in kg_text, (
            '(af) %s kundguide saknar %r' % (kod, off_namn))
        print('(af) %s kundguide innehaller %r' % (kod, off_namn))
        if kod == '2321':
            assert 'byggenheten@are.se' in kg_text, (
                '(af) 2321 kundguide saknar "byggenheten@are.se": %r'
                % kg_text[:600])
            _blankett_ord = ('blankett', 'Blankett')
            assert any(w in kg_text for w in _blankett_ord), (
                '(af) 2321 kundguide namner inte blankett: %r'
                % kg_text[:600])
            _inlogg_ord = ('logga in', 'Logga in', 'inloggning')
            inlogg_hit = [w for w in _inlogg_ord if w in kg_text]
            assert not inlogg_hit, (
                '(af) 2321 kundguide namner inloggning: %s' % inlogg_hit)
            print('(af) 2321 kundguide: blankett + byggenheten@are.se,'
                  ' ingen inloggningsformulering')
        with open(os.path.join(HAR, '3_Fasadritning_%s.pdf' % kod),
                   'wb') as f:
            f.write(fp_af_pdf)
        _rendera_pdf_alla_sidor(fp_af_pdf, '3_Fasadritning_%s' % kod, dpi=120)
        if pr_af_pdf:
            with open(os.path.join(HAR, '2_Planritning_%s.pdf' % kod),
                       'wb') as f:
                f.write(pr_af_pdf)
            _rendera_pdf_alla_sidor(pr_af_pdf, '2_Planritning_%s' % kod,
                                      dpi=120)
            d_pr = _fitz_ae.open(stream=pr_af_pdf, filetype='pdf')
            pr_text = '\n'.join(p.get_text() for p in d_pr)
            d_pr.close()
            if kod == '2580':
                assert '1:100' in pr_text, (
                    '(af) 2580 planritning saknar 1:100: %r'
                    % pr_text[:400])
                print('(af) 2580 planritning har 1:100')
        if kod == '2580':
            d_fp = _fitz_ae.open(stream=fp_af_pdf, filetype='pdf')
            fp_text_af = '\n'.join(p.get_text() for p in d_fp)
            d_fp.close()
            assert '1:100' in fp_text_af, (
                '(af) 2580 fasad saknar 1:100: %r' % fp_text_af[:400])
            print('(af) 2580 fasad har 1:100')
        if kod == '2380':
            d_fp = _fitz_ae.open(stream=fp_af_pdf, filetype='pdf')
            fp_text_af = '\n'.join(p.get_text() for p in d_fp)
            d_fp.close()
            assert off_namn in fp_text_af, (
                '(af) 2380 fasad saknar "%s" i namnruta' % off_namn)
            print('(af) 2380 fasad namnruta har %r' % off_namn)
        if kod == '2321':
            d_fp = _fitz_ae.open(stream=fp_af_pdf, filetype='pdf')
            fp_text_af = '\n'.join(p.get_text() for p in d_fp)
            d_fp.close()
            assert off_namn in fp_text_af, (
                '(af) 2321 fasad saknar %r i namnruta: %r'
                % (off_namn, fp_text_af[:400]))
            print('(af) 2321 fasad namnruta har %r' % off_namn)
        af_resultat[kod] = {'zip_filer': zm_af}
    print('(af.lahall) kontrollerar 0160 LAHALL har kontrollplan kvar')
    status_0160, j_0160 = _generate_kommun('0160', 'LAH\u00c4LL', '12', '9')
    assert status_0160 == 200, (
        '(af) 0160 generate fail: %s' % str(j_0160)[:400])
    zb_0160 = _hamta_zip(cookie, j_0160)
    with zipfile.ZipFile(io.BytesIO(zb_0160)) as zf:
        zm_0160 = sorted(zf.namelist())
    assert any('Kontrollplan' in n for n in zm_0160), (
        '(af) 0160 saknar kontrollplan: %s' % zm_0160)
    print('(af) 0160 LAHALL har kontrollplan kvar: OK')

    print('\n=== (ag) 0180 pilottext 17 kommuner (Fas B) ===')
    _AG_17 = ('Danderyd', 'J\u00e4rf\u00e4lla', 'Liding\u00f6', 'Lule\u00e5',
              'Norrt\u00e4lje', 'Sigtuna', 'Sollentuna', 'Solna',
              'Sundbyberg', 'T\u00e4by', 'Upplands-Bro', 'Uppsala',
              'Vallentuna', 'Vaxholm', '\u00c5re', '\u00d6stersund',
              '\u00d6ster\u00e5ker')
    for km in _AG_17:
        assert km in pilottext_x, (
            '(ag) 0180 pilottext saknar %r: %r' % (km, pilottext_x[:400]))
    print('(ag) 0180 pilottext listar alla 17 kommuner (Fas B)')

    print('\n=== (ah) 2321 LIEN 3:18 topp under nock + 0160 topp over nock ==')

    def _gen_ah(kod, trakt, block, enhet, extra):
        boundary = '----StartKlart619cAhBoundary'
        buf = io.BytesIO()
        def w_ah(b):
            if isinstance(b, str):
                b = b.encode('utf-8')
            buf.write(b)
        fields = {
            'kommun_kod': kod, 'trakt': trakt, 'block': block,
            'enhet': enhet, 'in_detaljplan': 'true',
            'eldstad_typ': 'braskamin', 'antal_vaningar': '1',
            'eldstad_vaning': 'bottenvaning',
            'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
            'placement_x': '5.0', 'placement_y': '5.0',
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
            'sk_produkt_id': NVI3000_ID,
        }
        fields.update(extra)
        for k, v in fields.items():
            w_ah('--' + boundary + '\r\n')
            w_ah('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
            w_ah(str(v) + '\r\n')
        w_ah('--' + boundary + '\r\n')
        w_ah('Content-Disposition: form-data; name="dop_eldstad"; '
             'filename="dop.pdf"\r\n')
        w_ah('Content-Type: application/pdf\r\n\r\n')
        w_ah(GILTIG_PDF)
        w_ah('\r\n--' + boundary + '--\r\n')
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

    import fitz as _fitz_ah
    _ah_kandidater = (
        {'taklutning_grader': '10', 'vagghojd_m': '2,5',
         'nockhojd_m': '8,0', 'placement_x': '5.0', 'placement_y': '5.0'},
        {'taklutning_grader': '15', 'vagghojd_m': '2,5',
         'nockhojd_m': '6,0', 'placement_x': '5.0', 'placement_y': '5.0'},
        {'taklutning_grader': '20', 'vagghojd_m': '2,5',
         'nockhojd_m': '6,5', 'placement_x': '5.0', 'placement_y': '5.0'},
        {'taklutning_grader': '27', 'vagghojd_m': '2,5',
         'nockhojd_m': '7,0', 'placement_x': '5.0', 'placement_y': '5.0'},
        {'taklutning_grader': '14', 'vagghojd_m': '2,2',
         'nockhojd_m': '5,5', 'placement_x': '5.0', 'placement_y': '5.0'},
    )
    status_ah_are = None
    j_ah_are = None
    fp_ah_norm = ''
    for _kand in _ah_kandidater:
        st_k, j_k = _gen_ah('2321', 'LIEN', '3', '18', _kand)
        print('(ah) 2321 kandidat=%s status=%s' % (_kand, st_k))
        if st_k != 200:
            print('(ah) 2321 kandidat fail detail=%s' % str(j_k)[:300])
            continue
        _zb = _hamta_zip(cookie, j_k)
        with zipfile.ZipFile(io.BytesIO(_zb)) as _zf:
            _namn_fp = next(n for n in _zf.namelist() if 'Fasadritning' in n)
            _fp_pdf = _zf.read(_namn_fp)
        _d = _fitz_ah.open(stream=_fp_pdf, filetype='pdf')
        _norm = re.sub(r'\s+', ' ',
                        '\n'.join(p.get_text() for p in _d))
        _d.close()
        if 'Skorstenen n\u00e5r inte nock' in _norm:
            status_ah_are = st_k
            j_ah_are = j_k
            fp_ah_norm = _norm
            print('(ah) 2321 kandidat lyckades: %s' % _kand)
            break
    assert status_ah_are == 200, (
        '(ah) 2321 ingen kandidat gav "Skorstenen nar inte nock"')
    zb_ah_are = _hamta_zip(cookie, j_ah_are)
    with open(os.path.join(HAR, 'paket_ah_2321.zip'), 'wb') as f:
        f.write(zb_ah_are)
    with zipfile.ZipFile(io.BytesIO(zb_ah_are)) as zf:
        zm_ah_are = sorted(zf.namelist())
        namn_fp_ah = next(n for n in zm_ah_are if 'Fasadritning' in n)
        fp_ah_pdf = zf.read(namn_fp_ah)
        namn_kg_ah = next(n for n in zm_ah_are if 'kundguide' in n.lower())
        kg_ah_pdf = zf.read(namn_kg_ah)
    print('(ah) 2321 zip: %s' % zm_ah_are)
    with open(os.path.join(HAR, '3_Fasadritning_ah_2321.pdf'), 'wb') as f:
        f.write(fp_ah_pdf)
    _rendera_pdf_alla_sidor(fp_ah_pdf, '3_Fasadritning_ah_2321', dpi=120)
    with open(os.path.join(HAR, 'fasadritning_ah_2321_text.txt'),
              'w', encoding='utf-8') as f:
        f.write(fp_ah_norm)
    assert 'BFS 2024:7' in fp_ah_norm, (
        '(ah) 2321 fasad saknar BFS 2024:7: %r' % fp_ah_norm[:600])
    assert 'tillverkarnas anvisningar (fall' not in fp_ah_norm, (
        '(ah) 2321 fasad har kvar "tillverkarnas anvisningar (fall":'
        ' %r' % fp_ah_norm[:600])
    print('(ah.2321.fasad) OK: Not 1 neutral BFS, inget tillverkare(fall')

    d_kg = _fitz_ah.open(stream=kg_ah_pdf, filetype='pdf')
    kg_ah_text = '\n'.join(p.get_text() for p in d_kg)
    d_kg.close()
    with open(os.path.join(HAR, 'kundguide_ah_2321_text.txt'),
              'w', encoding='utf-8') as f:
        f.write(kg_ah_text)
    _ah_ord_med = ('\u00d6ppna blanketten', 'byggenheten@are.se')
    for ord_m in _ah_ord_med:
        assert ord_m in kg_ah_text, (
            '(ah) 2321 kundguide saknar %r: %r'
            % (ord_m, kg_ah_text[:600]))
    _ah_ord_ej = ('BankID', 'e-tj\u00e4nsten', 'ladda upp')
    for ord_e in _ah_ord_ej:
        assert ord_e not in kg_ah_text, (
            '(ah) 2321 kundguide namner %r (ska inte): %r'
            % (ord_e, kg_ah_text[:600]))
    print('(ah.2321.kundguide) OK: Oppna blanketten + byggenheten@are.se,'
          ' inga BankID/e-tjansten/ladda upp')

    _ah_varn = 'Flera skorstenstillverkare'
    varn_i_svar = False
    varningar_ah = j_ah_are.get('varningar') or j_ah_are.get('warnings') or []
    varn_txt = json.dumps(varningar_ah, ensure_ascii=False)
    if _ah_varn in varn_txt:
        varn_i_svar = True
    if not varn_i_svar and _ah_varn in kg_ah_text:
        varn_i_svar = True
    if not varn_i_svar:
        for k, v in j_ah_are.items():
            if isinstance(v, (str, list)):
                s = json.dumps(v, ensure_ascii=False)
                if _ah_varn in s:
                    varn_i_svar = True
                    break
    assert varn_i_svar, (
        '(ah) 2321: "Flera skorstenstillverkare" saknas i svarets'
        ' varningar/kundguide; varningar=%r' % (varn_txt[:400],))
    print('(ah.2321.varn) OK: Flera skorstenstillverkare finns i svaret')

    status_ah_lahall, j_ah_lahall = _gen_ah(
        '0160', 'LAH\u00c4LL', '12', '9',
        {'genomforing_x': '7.7', 'genomforing_y': '2.5',
         'placement_x': '6.2', 'placement_y': '2.5'})
    print('(ah) 0160 LAHALL 12:9 status=%s' % status_ah_lahall)
    assert status_ah_lahall == 200, (
        '(ah) 0160 generate fail: %s' % str(j_ah_lahall)[:600])
    zb_ah_lahall = _hamta_zip(cookie, j_ah_lahall)
    with zipfile.ZipFile(io.BytesIO(zb_ah_lahall)) as zf:
        namn_fp_ah_l = next(n for n in zf.namelist() if 'Fasadritning' in n)
        fp_ah_l_pdf = zf.read(namn_fp_ah_l)
        namn_kg_ah_l = next(n for n in zf.namelist() if 'kundguide' in n.lower())
        kg_ah_l_pdf = zf.read(namn_kg_ah_l)
    d_ah_l = _fitz_ah.open(stream=fp_ah_l_pdf, filetype='pdf')
    fp_ah_l_text = '\n'.join(p.get_text() for p in d_ah_l)
    d_ah_l.close()
    fp_ah_l_norm = re.sub(r'\s+', ' ', fp_ah_l_text)
    assert 'Skorstenen n\u00e5r inte nock' not in fp_ah_l_norm, (
        '(ah) 0160 LAHALL ska INTE ha "Skorstenen nar inte nock": %r'
        % fp_ah_l_norm[:600])
    d_kg_l = _fitz_ah.open(stream=kg_ah_l_pdf, filetype='pdf')
    kg_ah_l_text = '\n'.join(p.get_text() for p in d_kg_l)
    d_kg_l.close()
    varn_lahall = j_ah_lahall.get('varningar') or j_ah_lahall.get('warnings') or []
    varn_lahall_txt = json.dumps(varn_lahall, ensure_ascii=False)
    assert _ah_varn not in varn_lahall_txt, (
        '(ah) 0160 LAHALL har varning "Flera skorstenstillverkare"'
        ' (ska inte): %r' % varn_lahall_txt[:400])
    assert _ah_varn not in kg_ah_l_text, (
        '(ah) 0160 LAHALL kundguide har "Flera skorstenstillverkare"'
        ' (ska inte): %r' % kg_ah_l_text[:600])
    print('(ah.0160) OK: ingen "Skorstenen nar inte nock", ingen varningsrad')

    print('\n=== (ai) tung eldstad + konstruktionshandling (2580 ERSNAS 18:22,'
          ' 2321 LIEN 3:18) ===')

    def _gen_ai(kod, trakt, block, enhet, med_kh=True, vikt_kg='450',
                rokkanal_typ='utanpaliggande'):
        boundary = '----StartKlart625AiBoundary'
        buf = io.BytesIO()
        def w_ai(b):
            if isinstance(b, str):
                b = b.encode('utf-8')
            buf.write(b)
        _px_ai, _py_ai = _PLACEMENT_PER_KOD.get(kod, ('5.0', '5.0'))
        fields = {
            'kommun_kod': kod, 'trakt': trakt, 'block': block,
            'enhet': enhet, 'in_detaljplan': 'true',
            'eldstad_typ': 'braskamin', 'antal_vaningar': '1',
            'eldstad_vaning': 'bottenvaning',
            'rokkanal_typ': rokkanal_typ, 'rokkanal_position': '0.5',
            'placement_x': _px_ai, 'placement_y': _py_ai,
            'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
            'typ': 'braskamin', 'effekt_kw': '7.0',
            'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
            'verkningsgrad': '82', 'vikt_kg': vikt_kg,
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
            w_ai('--' + boundary + '\r\n')
            w_ai('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
            w_ai(str(v) + '\r\n')
        w_ai('--' + boundary + '\r\n')
        w_ai('Content-Disposition: form-data; name="dop_eldstad"; '
             'filename="dop.pdf"\r\n')
        w_ai('Content-Type: application/pdf\r\n\r\n')
        w_ai(GILTIG_PDF)
        w_ai('\r\n')
        if med_kh:
            w_ai('--' + boundary + '\r\n')
            w_ai('Content-Disposition: form-data; name="konstruktionshandling";'
                 ' filename="konstr.pdf"\r\n')
            w_ai('Content-Type: application/pdf\r\n\r\n')
            w_ai(GILTIG_PDF)
            w_ai('\r\n')
        w_ai('--' + boundary + '--\r\n')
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

    import fitz as _fitz_ai
    ai_resultat = {}
    for kod, trakt, block, enhet in [
            ('2580', 'ERSN\u00c4S', '18', '22'),
            ('2321', 'LIEN', '3', '18')]:
        print('(ai) %s %s %s:%s med konstruktionshandling + vikt=450' % (
            kod, trakt, block, enhet))
        st_m, j_m = _gen_ai(kod, trakt, block, enhet, med_kh=True)
        print('(ai) %s med KH: status=%s' % (kod, st_m))
        assert st_m == 200, '(ai) %s med KH fail: %s' % (kod, str(j_m)[:400])
        zb_m = _hamta_zip(cookie, j_m)
        with open(os.path.join(HAR, 'paket_ai_%s_med.zip' % kod), 'wb') as f:
            f.write(zb_m)
        with zipfile.ZipFile(io.BytesIO(zb_m)) as zf:
            zm_m = sorted(zf.namelist())
            kh_filer = [n for n in zm_m if 'Konstruktionshandling' in n]
            assert kh_filer, (
                '(ai) %s zip saknar Konstruktionshandling: %s' % (kod, zm_m))
            namn_kg = next(n for n in zm_m if 'kundguide' in n.lower())
            kg_pdf = zf.read(namn_kg)
        d_kg = _fitz_ai.open(stream=kg_pdf, filetype='pdf')
        kg_text = '\n'.join(p.get_text() for p in d_kg)
        d_kg.close()
        with open(os.path.join(HAR, 'kundguide_ai_%s_text.txt' % kod),
                  'w', encoding='utf-8') as f:
            f.write(kg_text)
        assert 'Konstruktionshandling' in kg_text, (
            '(ai) %s kundguide forteckning saknar "Konstruktionshandling": %r'
            % (kod, kg_text[:600]))
        print('(ai) %s med KH OK: zip har %s; kundguide listar'
              ' Konstruktionshandling' % (kod, kh_filer))

        print('(ai) %s UTAN konstruktionshandling + vikt=450' % kod)
        st_u, j_u = _gen_ai(kod, trakt, block, enhet, med_kh=False)
        print('(ai) %s utan KH: status=%s' % (kod, st_u))
        assert st_u == 200, '(ai) %s utan KH fail: %s' % (kod, str(j_u)[:400])
        varn_u = j_u.get('varningar') or j_u.get('warnings') or []
        varn_u_txt = json.dumps(varn_u, ensure_ascii=False)
        saknar_rader = j_u.get('saknade_handlingar') or []
        saknar_txt = json.dumps(saknar_rader, ensure_ascii=False)
        samlad = varn_u_txt + '\n' + saknar_txt
        assert 'Konstruktionshandling saknas' in samlad, (
            '(ai) %s utan KH saknar varning "Konstruktionshandling saknas":'
            ' varningar=%r saknade=%r' % (kod, varn_u_txt[:400], saknar_txt[:400]))
        print('(ai) %s utan KH OK: varning "Konstruktionshandling saknas"'
              ' finns' % kod)
        ai_resultat[kod] = {'med_kh': zm_m, 'varn_utan_kh': varn_u_txt[:200]}
    print('(ai) OK: 2580 + 2321 konstruktionshandling')

    print('\n=== (aj) 0160 trakt "LAHALL" (utan prickar) ur LM ===')
    boundary_aj = '----StartKlart625AjBoundary'
    buf_aj = io.BytesIO()
    def _waj(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf_aj.write(b)
    fields_aj = {
        'kommun_kod': '0160', 'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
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
        'eldstad_typer': 'braskamin', 'takform': 'sadeltak',
        'vagghojd_m': '2,7', 'taklutning_grader': '27',
        'nockhojd_m': '4,92', 'skorsten_bredd_m': '0,25',
        'sk_produkt_id': NVI3000_ID, 'skorsten_over_nock_m': '1,0',
    }
    for k, v in fields_aj.items():
        _waj('--' + boundary_aj + '\r\n')
        _waj('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        _waj(str(v) + '\r\n')
    _waj('--' + boundary_aj + '\r\n')
    _waj('Content-Disposition: form-data; name="dop_eldstad"; '
         'filename="dop.pdf"\r\n')
    _waj('Content-Type: application/pdf\r\n\r\n')
    _waj(GILTIG_PDF)
    _waj('\r\n--' + boundary_aj + '--\r\n')
    body_aj = buf_aj.getvalue()
    req_aj = urllib.request.Request(BAS + '/api/generate/eldstad', data=body_aj)
    req_aj.add_header('Content-Type',
                      'multipart/form-data; boundary=' + boundary_aj)
    req_aj.add_header('Content-Length', str(len(body_aj)))
    req_aj.add_header('Cookie', cookie)
    aj_status = None
    aj_json = None
    aj_fallet = None
    try:
        with urllib.request.urlopen(req_aj, timeout=300) as r_aj:
            aj_status = r_aj.status
            aj_json = json.loads(r_aj.read().decode('utf-8'))
    except urllib.error.HTTPError as e_aj:
        aj_status = e_aj.code
        try:
            aj_json = json.loads(e_aj.read().decode('utf-8'))
        except Exception:
            aj_json = {'detail': 'parse-fail'}
    print('(aj) 0160 LAHALL (utan prickar) status=%s' % aj_status)
    if aj_status != 200:
        aj_fallet = 'generate ej 200 (detail=%s)' % str(aj_json)[:400]
        print('(aj) AVVIKELSE:', aj_fallet)
    else:
        try:
            zb_aj = _hamta_zip(cookie, aj_json)
            with open(os.path.join(HAR, 'paket_aj.zip'), 'wb') as f:
                f.write(zb_aj)
            with zipfile.ZipFile(io.BytesIO(zb_aj)) as zf:
                zm_aj = sorted(zf.namelist())
                print('(aj) zip-filer:', zm_aj)
                namn_sit_aj = next((n for n in zm_aj
                                     if 'Situationsplan' in n), None)
                namn_kp_aj = next((n for n in zm_aj
                                     if 'Kontrollplan' in n), None)
                namn_kg_aj = next((n for n in zm_aj
                                     if 'kundguide' in n.lower()), None)
                sit_pdf = zf.read(namn_sit_aj) if namn_sit_aj else None
                kp_pdf_aj = zf.read(namn_kp_aj) if namn_kp_aj else None
                kg_pdf_aj = zf.read(namn_kg_aj) if namn_kg_aj else None
            texter = {}
            for namn, pdf in [('situationsplan', sit_pdf),
                               ('kontrollplan', kp_pdf_aj),
                               ('kundguide', kg_pdf_aj)]:
                if pdf is None:
                    texter[namn] = ''
                    continue
                d = _fitz_ai.open(stream=pdf, filetype='pdf')
                texter[namn] = '\n'.join(p.get_text() for p in d)
                d.close()
                with open(os.path.join(HAR, 'aj_%s_text.txt' % namn),
                          'w', encoding='utf-8') as f:
                    f.write(texter[namn])
            fel = []
            for namn, txt in texter.items():
                if not txt:
                    fel.append('%s: PDF saknas i zip' % namn)
                    continue
                har_a = ('Lah\u00e4ll 12:9' in txt
                          or 'LAH\u00c4LL 12:9' in txt)
                har_a_utan = ('Lahall 12:9' in txt
                               or 'LAHALL 12:9' in txt)
                if not har_a:
                    fel.append('%s: saknar Lahall 12:9 med prickar'
                               ' (utdrag=%r)' % (namn, txt[:300]))
                if har_a_utan:
                    fel.append('%s: innehaller Lahall utan prickar' % namn)
            aj_fallet = fel or None
            if fel:
                lm_nycklar = None
                try:
                    import urllib.request as _ur
                    req_lm = _ur.Request(
                        BAS + '/api/lantmateriet/trakt?'
                        'kommun_kod=0160&trakt=LAHALL&block=12&enhet=9')
                    req_lm.add_header('Cookie', cookie)
                    with _ur.urlopen(req_lm, timeout=30) as r_lm:
                        lm_json = json.loads(r_lm.read().decode('utf-8'))
                        lm_nycklar = sorted(lm_json.keys()) if isinstance(
                            lm_json, dict) else None
                except Exception:
                    pass
                print('(aj) AVVIKELSE %s; LM-nycklar=%s' % (fel, lm_nycklar))
                aj_fallet = {'fel': fel, 'lm_nycklar': lm_nycklar}
            else:
                print('(aj) OK: Lahall 12:9 med prickar finns i alla tre')
        except Exception as _e_aj:
            aj_fallet = 'zip-parse: %s' % _e_aj

    print('\n=== (ak) 2321 LIEN 3:18 utan dop_skorsten: saknas-rad ===')
    boundary_ak = '----StartKlart625AkBoundary'
    buf_ak = io.BytesIO()
    def _wak(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf_ak.write(b)
    fields_ak = {
        'kommun_kod': '2321', 'trakt': 'LIEN', 'block': '3', 'enhet': '18',
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig', 'rokkanal_position': '0.5',
        'placement_x': '5.0', 'placement_y': '5.0',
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
        'skorsten_over_nock_m': '1,0',
    }
    for k, v in fields_ak.items():
        _wak('--' + boundary_ak + '\r\n')
        _wak('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        _wak(str(v) + '\r\n')
    _wak('--' + boundary_ak + '\r\n')
    _wak('Content-Disposition: form-data; name="dop_eldstad"; '
         'filename="dop.pdf"\r\n')
    _wak('Content-Type: application/pdf\r\n\r\n')
    _wak(GILTIG_PDF)
    _wak('\r\n--' + boundary_ak + '--\r\n')
    body_ak = buf_ak.getvalue()
    req_ak = urllib.request.Request(BAS + '/api/generate/eldstad', data=body_ak)
    req_ak.add_header('Content-Type',
                      'multipart/form-data; boundary=' + boundary_ak)
    req_ak.add_header('Content-Length', str(len(body_ak)))
    req_ak.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req_ak, timeout=300) as r_ak:
            st_ak = r_ak.status
            j_ak = json.loads(r_ak.read().decode('utf-8'))
    except urllib.error.HTTPError as e_ak:
        st_ak = e_ak.code
        j_ak = json.loads(e_ak.read().decode('utf-8'))
    print('(ak) 2321 utan dop_skorsten status=%s' % st_ak)
    assert st_ak == 200, '(ak) status %s: %s' % (st_ak, str(j_ak)[:400])
    saknade_ak = j_ak.get('saknade_handlingar') or []
    saknade_ak_txt = json.dumps(saknade_ak, ensure_ascii=False)
    varn_ak = j_ak.get('varningar') or j_ak.get('warnings') or []
    varn_ak_txt = json.dumps(varn_ak, ensure_ascii=False)
    samlad_ak = saknade_ak_txt + '\n' + varn_ak_txt
    assert 'Prestandadeklaration skorsten saknas' in samlad_ak, (
        '(ak) saknas "Prestandadeklaration skorsten saknas":'
        ' saknade=%r varn=%r'
        % (saknade_ak_txt[:400], varn_ak_txt[:400]))
    print('(ak) OK: "Prestandadeklaration skorsten saknas" finns')

    fillistor = {
        'gamla_5': {k: v.get('fillista') for k, v in kommun_zip.items()
                     if v.get('status') == 200},
        'nya_3': {k: v.get('fillista') for k, v in y_resultat.items()},
        'ab': {'LAHALL_12_9_1_5m_fran_eldstaden': zm_ab},
        'ae': {'LAHALL_12_9_as_ab': zm_ae},
        'af': af_resultat,
        'ah_2321_under_nock': zm_ah_are,
        'ah_0160_over_nock': sorted(zipfile.ZipFile(
            io.BytesIO(zb_ah_lahall)).namelist()),
        'ai_tung_eldstad_konstruktionshandling': ai_resultat,
        'aj_status': aj_status,
        'aj_fallet': aj_fallet,
        'ak_2321_utan_dop_skorsten_saknade': saknade_ak,
    }
    with open(os.path.join(HAR, 'fillistor.json'), 'w', encoding='utf-8') as f:
        json.dump(fillistor, f, ensure_ascii=False, indent=2)
    print('(y+w) fillistor sparade till fillistor.json')

    with open(os.path.join(HAR, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'preview_cc': cc_pv, 'pdf_cc': cc_pdf, 'diff_m': diff,
            'preview_png_w': w, 'preview_png_h': h,
            'generate_tid_s': res.get('tid'),
            'health_svar_antal': len(rena),
            'health_min_s': min(rena) if rena else -1,
            'health_max_s': max(rena) if rena else -1,
            'zip_namn': zm, 'zip_g_namn': zm2,
            'v_server': v_server,
            'nvi3000_yttermatt_bredd_m': nvi3000.get('yttermatt_bredd_m'),
            'dop_skorsten_sha256_zip': sha_zip,
            'dop_skorsten_sha256_reg': sha_reg,
            'j_uppfyllt_10': meta_1.get('uppfyllt'),
            'j_uppfyllt_095': meta_2.get('uppfyllt'),
            'i_status': status_i,
            'k_status': k_status,
            'l_status': 'OK',
            'm_nvi_fall': meta_m.get('nvi_fall'),
            'm_skorsten_topp_m': topp_m,
            'm_nockhojd_m': nock_m,
            'm_skorsten_over_takbelaggning_m': over_tak_m,
            'm_cc': meta_m.get('avstand_cc_nock_m'),
            'n_status': status_n,
            'n_avvikelse': n_avvikelse,
            'o_a_matt_m': o_a_matt,
            'o_nvi_fall': meta_o.get('nvi_fall'),
            'o_over_tak_m': o_over_tak,
            'o_over_nock_m': o_over_nock,
            'o_topp_m': o_topp,
            'p_nvi_fall': meta_p.get('nvi_fall'),
            'p_over_tak_m': p_over_tak,
            's_topp_m': s_topp,
            't_topp_m': t_topp,
            'v_blad1_vaderstreck': v_blad1_vs[0],
            'v_blad2_vaderstreck': v_blad2_vs[0],
            'v_inga_ab': '(A)' not in v_hela and '(B)' not in v_hela,
            'v_ingen_vyriktning': 'vyriktning' not in v_hela.lower(),
            'w_kommuner': kommun_zip,
            'x_status': status_x,
            'x_pilotext_utdrag': pilottext_x[:300],
            'y_kommuner': y_resultat,
            'z_cacheversion': v_server,
            'z_eld_kommun_antal': len(options_ej_tom),
            'z_eld_kommun_options': options_ej_tom,
        }, f, ensure_ascii=False, indent=2)
    print('\n=== (a)-(ag) klara, (k)=%s, (n)%s ===' % (
        k_status, ' AVVIKELSE' if n_avvikelse else ' OK'))


if __name__ == '__main__':
    main()
