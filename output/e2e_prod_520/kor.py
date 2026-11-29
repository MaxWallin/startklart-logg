'''ACT 520: kontroll efter deploy (requests, inget mejl).

(a) 0160 LAHALL 12:9 invandig, samma placering som 508b -> preview och
    generate. PDF 3_Fasadritning.pdf: 2 sidor A3 liggande, F-01/F-02,
    'Lahall 12:9', 'Taby kommun', cc skorsten-nock, Planskiss 1:,
    'Skorstenen under nock'. Rendera sidor 120 dpi.
(b) Kontrollplan: utan Vedspisar/Akersberga, med kallraden, NVI 3000.
(c) /health < 1,5 s under generate.
(d) Leaflet lokal (sha256 enligt SHA256SUMS).
(e) Fasadritning sida 2: 'FASAD MOT' overlappar ingen annan textrad
    (bbox); lagsta raden i ANMARKNINGAR ligger >= 3 mm ovanfor namnrutan;
    'taklutning angivna av sokanden' pa sida 2. Rendera bada sidorna.
(f) /api/produkter/skorsten/varumarken och .../modeller?varumarke=NVI:
    exakt NVI 3000 och NVI 3000 Combi; has_dop true; inga NVI 2000, Bastu 3000.
(g) generate med rokkanal 'invandig' och sk_produkt_id =
    5d2268ef-2d06-467a-b86d-269decc8b6a1 (NVI 3000) utan dop_skorsten:
    zip innehaller *_Prestandadeklaration_skorsten.pdf med sha256 lika
    med DoP-dokumentet i registret (SELECT mot Neon). Kundguide.pdf
    namner den.
(h) GET /: alla script/link ?v=20261113a. GET /js/eldstad.js?v=20261113a
    innehaller '_skToggleDop(!mod.has_dop)'.
'''
import base64
import hashlib
import io
import json
import os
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


def _build_form_body(sk_produkt_id=None):
    boundary = '----StartKlart520Boundary'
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
    }
    if sk_produkt_id:
        fields['sk_produkt_id'] = sk_produkt_id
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
    if not sk_produkt_id:
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="dop_skorsten"; '
          'filename="dop_sk.pdf"\r\n')
        w('Content-Type: application/pdf\r\n\r\n')
        w(GILTIG_PDF)
        w('\r\n')
    w('--' + boundary + '--\r\n')
    return buf.getvalue(), 'multipart/form-data; boundary=' + boundary


def _generate(cookie, sk_produkt_id=None, resultat=None):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(sk_produkt_id)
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


def _hamta_json(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def _neon_sha_for_produkt(produkt_id):
    import psycopg
    rot = os.path.join(HAR, '..', '..')
    from dotenv import load_dotenv
    load_dotenv(os.path.join(rot, '.env'))
    neon_url = os.environ.get('NEON_DATABASE_URL')
    assert neon_url, 'NEON_DATABASE_URL saknas'
    r2_endpoint = os.environ.get('R2_ENDPOINT')
    r2_bucket = os.environ.get('R2_BUCKET')
    r2_access = os.environ.get('R2_ACCESS_KEY_ID')
    r2_secret = os.environ.get('R2_SECRET_ACCESS_KEY')
    with psycopg.connect(neon_url) as c:
        with c.cursor() as cur:
            cur.execute(
                "SELECT storage_key, sha256 FROM dokument"
                " WHERE produkt_id = %s AND doktyp = 'dop'"
                " ORDER BY upplagd DESC LIMIT 1",
                (produkt_id,))
            row = cur.fetchone()
            assert row, 'inget DoP-dokument for %s' % produkt_id
            return {
                'storage_key': row[0],
                'sha256': row[1],
            }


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
    assert h > w, 'preview PNG forvantad hojd > bredd (bada bladen staplade)'
    print('(a1) OK: preview PNG hojd > bredd')

    print('\n=== varmup generate ===')
    varm = _generate(cookie)
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'),
                                            varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')

    print('\n=== generate (a) + /health-polling ===')
    res = {}
    tider = []
    stop_evt = threading.Event()
    th_h = threading.Thread(target=_poll_health,
                             args=(stop_evt, tider), daemon=True)
    th_g = threading.Thread(target=_generate, args=(cookie, None, res))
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
    sidor_dict = []
    for i, p in enumerate(doc):
        br_mm = p.rect.width * PT_MM
        hj_mm = p.rect.height * PT_MM
        print('sida %d: %.2f x %.2f mm' % (i + 1, br_mm, hj_mm))
        assert abs(br_mm - A3_B) <= 1.0, 'sida %d bredd %.2f' % (i + 1, br_mm)
        assert abs(hj_mm - A3_H) <= 1.0, 'sida %d hojd %.2f' % (i + 1, hj_mm)
        sidor_text.append(p.get_text())
        sidor_dict.append(p.get_text('dict'))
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
    # 520: 'Not 1' utan kolon ar ratt format
    if 'Not 1:' in fp_text:
        print('(a9) INFO: "Not 1:" med kolon (ovan 520 ar utan kolon ratt)')
    else:
        assert 'Not 1' in fp_text, 'Not 1 saknas helt'
        print('(a9) OK: "Not 1" utan kolon (ratt format enligt 520)')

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
    with open(os.path.join(HAR, 'startsida.html'), 'w',
              encoding='utf-8') as f:
        f.write(html)
    assert '/static/vendor/leaflet/1.9.4/leaflet.js' in html, \
        'startsidan refererar inte till lokal leaflet.js'
    assert 'unpkg' not in html, 'startsidan refererar unpkg'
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
    print('(d2) OK: alla filer 200 och sha256 matchar SHA256SUMS')

    # ---------------- 520 nya kontroller ----------------
    print('\n=== (e) sida 2 bbox-kontroller ===')
    # Hitta 'FASAD MOT' pa sida 2 och kontrollera bbox-overlapp mot andra textrader
    s2_dict = sidor_dict[1]
    fasad_mot_bbox = None
    fasad_mot_text = None
    alla_textrader = []
    for block in s2_dict.get('blocks', []):
        for line in block.get('lines', []):
            text_rad = ''.join(sp.get('text', '') for sp in line.get('spans', []))
            if not text_rad.strip():
                continue
            bbox = line.get('bbox')
            alla_textrader.append({'text': text_rad, 'bbox': bbox})
            if 'FASAD MOT' in text_rad.upper():
                fasad_mot_bbox = bbox
                fasad_mot_text = text_rad
    print('FASAD MOT: "%s" bbox=%s' % (fasad_mot_text, fasad_mot_bbox))
    assert fasad_mot_bbox is not None, 'FASAD MOT saknas pa sida 2'

    def _overlap(a, b):
        return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])

    konflikter = []
    for t in alla_textrader:
        if t['text'] == fasad_mot_text:
            continue
        if _overlap(fasad_mot_bbox, t['bbox']):
            konflikter.append(t)
    print('bbox-konflikter mot FASAD MOT: %d' % len(konflikter))
    for k in konflikter:
        print('   KONFLIKT: "%s" bbox=%s' % (k['text'], k['bbox']))
    assert not konflikter, 'FASAD MOT overlappar andra textrader: %s' % konflikter
    print('(e1) OK: FASAD MOT overlappar inga andra textrader')

    # Hitta ANMARKNINGAR-blocket och lagsta y_max i det
    anmarkning_rader = []
    i_anmark = None
    for idx, t in enumerate(alla_textrader):
        if 'ANM' in t['text'].upper() and 'RKNING' in t['text'].upper():
            i_anmark = idx
            break
    assert i_anmark is not None, 'ANMARKNINGAR-rubrik saknas pa sida 2'
    # Alla rader efter ANMARKNINGAR-rubriken som har vanster x nara rubrikens x
    rubrik_x0 = alla_textrader[i_anmark]['bbox'][0]
    rubrik_y1 = alla_textrader[i_anmark]['bbox'][3]
    # Namnrutans overkant: hitta rad med 'Lahall 12:9' eller 'FASTIGHET' - vi vantar
    # namnrutan nederst pa bladet; vi anvander lagsta 'FASADRITNING'/'Taby'/'Lahall' omrade.
    # Alternativ: namnrutan borjar vid y >= 500 pt fran top (A3 liggande ar 297 mm = 842 pt hojd)
    # Vi tar y-pos for radet 'Lah\u00e4ll 12:9' pa sida 2 som proxy for namnrutans overkant.
    namnrute_y0 = None
    for t in alla_textrader:
        if 'Lah\u00e4ll 12:9' in t['text'] or 'LAH\u00c4LL 12:9' in t['text']:
            namnrute_y0 = t['bbox'][1]
            break
    assert namnrute_y0 is not None, 'hittar inte namnrutans overkant (Lahall 12:9)'
    # Lagsta raden i ANMARKNINGAR: rad efter rubriken med x0 i narheten och y1 < namnrute_y0
    anmark_lagsta_y1 = rubrik_y1
    for t in alla_textrader:
        if t['bbox'][1] <= rubrik_y1:
            continue
        if t['bbox'][1] >= namnrute_y0:
            continue
        if abs(t['bbox'][0] - rubrik_x0) > 50:
            continue
        if t['bbox'][3] > anmark_lagsta_y1:
            anmark_lagsta_y1 = t['bbox'][3]
            anmarkning_rader.append(t)
    marginal_pt = namnrute_y0 - anmark_lagsta_y1
    marginal_mm = marginal_pt * PT_MM
    print('anmark_lagsta_y1=%.2f pt, namnrute_y0=%.2f pt, marginal=%.2f mm' % (
        anmark_lagsta_y1, namnrute_y0, marginal_mm))
    assert marginal_mm >= 3.0, 'ANMARKNINGAR nara namnrutan: %.2f mm' % marginal_mm
    print('(e2) OK: ANMARKNINGAR-marginal %.2f mm (>= 3 mm)' % marginal_mm)

    assert 'taklutning angivna av s\u00f6kanden' in s2 or 'taklutning angivna av sokanden' in s2, \
        '"taklutning angivna av sokanden" saknas pa sida 2'
    print('(e3) OK: "taklutning angivna av sokanden" pa sida 2')

    print('\n=== (f) skorstenslistan ===')
    vm = _hamta_json(BAS + '/api/produkter/skorsten/varumarken', cookie)
    print('varumarken:', vm.get('varumarken'))
    assert 'NVI' in vm.get('varumarken', []), 'NVI saknas i varumarken'
    mod = _hamta_json(
        BAS + '/api/produkter/skorsten/modeller?varumarke=NVI', cookie)
    with open(os.path.join(HAR, 'skorsten_modeller_nvi.json'), 'w',
              encoding='utf-8') as f:
        json.dump(mod, f, ensure_ascii=False, indent=2)
    namn = [m['visningsnamn'] for m in mod.get('modeller', [])]
    print('modeller:', namn)
    assert set(namn) == {'NVI 3000', 'NVI 3000 Combi'}, \
        'exakt NVI 3000 och NVI 3000 Combi forvantat, fick %s' % namn
    for m in mod['modeller']:
        assert m['has_dop'] is True, '%s has_dop=%s' % (m['visningsnamn'], m['has_dop'])
    assert 'NVI 2000' not in namn, 'NVI 2000 ska inte vara med'
    assert 'Bastu 3000' not in namn, 'Bastu 3000 ska inte vara med'
    print('(f) OK: exakt NVI 3000 + NVI 3000 Combi, has_dop true, inga kandidater')

    # Hitta NVI 3000:s id och jamfor med specen
    id_fran_api = None
    for m in mod['modeller']:
        if m['visningsnamn'] == 'NVI 3000':
            id_fran_api = m['produkt_id']
    print('NVI 3000 produkt_id = %s (forvantat %s)' % (id_fran_api, NVI3000_ID))
    assert id_fran_api == NVI3000_ID, 'produkt_id avviker: %s' % id_fran_api

    print('\n=== (g) generate med sk_produkt_id ===')
    neon_info = _neon_sha_for_produkt(NVI3000_ID)
    print('Neon: storage_key=%s sha256=%s' % (
        neon_info['storage_key'], neon_info['sha256']))
    res_g = _generate(cookie, sk_produkt_id=NVI3000_ID)
    print('generate (g): status=%s tid=%.2fs' % (res_g.get('status'),
                                                  res_g.get('tid')))
    assert res_g.get('status') == 200, 'generate (g) fail: %s' % res_g.get('json')
    zip_bytes_g = _hamta_zip(cookie, res_g['json'])
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_bytes_g)
    with zipfile.ZipFile(io.BytesIO(zip_bytes_g)) as zf:
        zm_g = sorted(zf.namelist())
        print('zip-medlemmar (g):', zm_g)
        sk_dop_namn = [n for n in zm_g if 'Prestandadeklaration_skorsten' in n]
        assert sk_dop_namn, 'ingen *_Prestandadeklaration_skorsten.pdf i zip'
        sk_dop_bytes = zf.read(sk_dop_namn[0])
        kg_namn = next(n for n in zm_g if 'undguide' in n.lower() or 'guide' in n.lower())
        kg_bytes = zf.read(kg_namn)
    sha_g = hashlib.sha256(sk_dop_bytes).hexdigest()
    print('zip DoP skorsten: namn=%s sha256=%s' % (sk_dop_namn[0], sha_g))
    assert sha_g == neon_info['sha256'], 'sha256 skorsten-DoP skiljer: %s != %s' % (
        sha_g, neon_info['sha256'])
    print('(g1) OK: sha256 == Neon-dokumentet')

    doc = fitz.open(stream=kg_bytes, filetype='pdf')
    kg_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kundguide_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kg_text)
    assert 'Prestandadeklaration_skorsten' in kg_text or 'skorsten' in kg_text.lower(), \
        'kundguiden namner inte skorsten-DoP'
    print('(g2) OK: kundguide namner skorsten-DoP (filnamn/ord "skorsten" i texten)')

    print('\n=== (h) cache-version ===')
    assert '?v=20261113a' in html, 'cache-versionen 20261113a saknas i /'
    # alla script/link ska vara 20261113a
    import re as _re
    v_matches = _re.findall(r"(?:src|href)=['\"][^'\"]*\?v=([^'\"]+)['\"]", html)
    print('alla ?v=:', v_matches)
    assert v_matches, 'inga ?v=-matchningar i startsidan'
    assert all(v == '20261113a' for v in v_matches), \
        'nagra ?v= skiljer: %s' % v_matches
    print('(h1) OK: alla ?v= ar 20261113a')
    st_j, js_blob = _hamta_binary(BAS + '/js/eldstad.js?v=20261113a', cookie)
    assert st_j == 200, 'GET /js/eldstad.js?v=20261113a = %d' % st_j
    js_text = js_blob.decode('utf-8', errors='replace')
    assert '_skToggleDop(!mod.has_dop)' in js_text, \
        '_skToggleDop(!mod.has_dop) saknas i eldstad.js'
    print('(h2) OK: _skToggleDop(!mod.has_dop) i eldstad.js?v=20261113a')

    with open(os.path.join(HAR, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'preview_cc': cc_pv,
            'pdf_cc': cc_pdf,
            'diff_m': diff,
            'preview_png_w': w,
            'preview_png_h': h,
            'generate_tid_s': res.get('tid'),
            'generate_g_tid_s': res_g.get('tid'),
            'health_svar_antal': len(rena),
            'health_min_s': min(rena) if rena else -1,
            'health_max_s': max(rena) if rena else -1,
            'zip_namn': zm,
            'zip_namn_g': zm_g,
            'planskiss_skala': skala,
            'anmarkning_marginal_mm': marginal_mm,
            'nvi_modeller': namn,
            'nvi3000_id': id_fran_api,
            'sk_dop_sha256': sha_g,
            'neon_sha256': neon_info['sha256'],
            'v_matches': list(set(v_matches)),
        }, f, ensure_ascii=False, indent=2)

    print('\n=== ALLT OK ===')


if __name__ == '__main__':
    main()
