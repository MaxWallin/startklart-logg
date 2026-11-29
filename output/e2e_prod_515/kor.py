'''ACD 515: kontroll i produktion efter deploy.

Krav enligt spec:
(a) 0160 LAHALL 12:9 invandig (samma placering som 498/508b). POST
    /api/eldstad/fasad_forhandsvisning: meta.avstand_cc_nock_m finns, PNG h>w.
    POST /api/generate/eldstad -> 200. 3_Fasadritning.pdf: 2 sidor A3
    liggande, FASADRITNING, F-01 sida 1, F-02 sida 2, Lahall 12:9 + Taby
    kommun i namnrutan, 'Avstand cc skorsten-nock' == preview inom 0,01 m,
    'Planskiss 1:' 200/250/300/400, 'Skorstenen under nock', 'Not 1' (med
    eller utan kolon). Rendera bada sidorna + preview till PNG 120 dpi.
(b) Kontrollplan utan Vedspisar/Akersberga, med kallraden, NVI 3000 i
    fasadritningens text.
(c) /health pollas var 0,2 s under genereringen: alla svar < 1,5 s.
(d) Leaflet: GET / har /static/vendor/leaflet/1.9.4/leaflet.js och inte
    unpkg; GET css/js/5 bilder = 200 och sha256 lika med SHA256SUMS i repot.
(e) I 3_Fasadritning.pdf sida 2 overlappar rubriken 'FASAD MOT' ingen
    annan textrad; lagsta raden i ANMARKNINGAR >= 3 mm over namnrutan;
    'taklutning angivna av sokanden' finns pa sida 2.
(f) GET /api/produkter/skorsten/varumarken (med pilotkod) -> har NVI; GET
    /api/produkter/skorsten/modeller?varumarke=NVI visar NVI 3000 T450 och
    NVI 3000 T450 Combi (has_dop true), inga NVI 2000, Bastu 3000.
(g) POST /api/generate/eldstad som (a) men rokkanal 'ny' skorsten med
    sk_produkt_id = NVI 3000 T450 (ur (f)): zip innehaller
    *_Prestandadeklaration_skorsten.pdf med sha256 lika med dokumentet i
    registret (SELECT), och kundguide.pdf namner den.
'''
import base64
import hashlib
import io
import json
import os
import re
import struct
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


def _build_form_body(placement_x, placement_y, rokkanal_typ='invandig',
                     sk_produkt_id=None, include_dop_skorsten=False):
    boundary = '----StartKlart515Boundary'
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
    if include_dop_skorsten:
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="dop_skorsten"; '
          'filename="dop_sk.pdf"\r\n')
        w('Content-Type: application/pdf\r\n\r\n')
        w(GILTIG_PDF)
        w('\r\n')
    w('--' + boundary + '--\r\n')
    return buf.getvalue(), 'multipart/form-data; boundary=' + boundary


def _generate(cookie, resultat=None, **kwargs):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(_PX, _PY, **kwargs)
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


def _get_json(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def _bbox_for_phrase(page, phrase):
    rects = page.search_for(phrase)
    if not rects:
        return None
    return rects[0]


def _rows_sida2(page):
    '''Hamta ord sorterade per rad (y) pa sida 2.'''
    words = page.get_text('words')
    rader = {}
    for w in words:
        x0, y0, x1, y1, txt, bno, lno, wno = w
        nyckel = round(y0, 1)
        rader.setdefault(nyckel, []).append((x0, y0, x1, y1, txt))
    return rader


def _kolla_fasad_mot_overlapp(page):
    '''Rubriken 'FASAD MOT <vaderstreck> (<beteckning>)' pa sida 2 far inte
    overlappas av CC-matt-raden (510-buggen). Vi definierar rubrikord brett
    (FASAD, MOT, vaderstreck, enskilda bokstavs-parenteser som '(B)') och
    flaggar ord som ar matt- eller brodtext.'''
    rects = page.search_for('FASAD MOT')
    assert rects, 'FASAD MOT inte funnet'
    rub_rect = rects[0]
    r_y0, r_y1 = rub_rect.y0, rub_rect.y1
    vaderstreck = ('NORR', 'S\u00d6DER', 'SODER', '\u00d6STER', 'OSTER',
                    'V\u00c4STER', 'VASTER')
    rubrikord = {'FASAD', 'MOT'} | set(vaderstreck)
    paren_re = re.compile(r'^\(?[A-Z]\)?$')
    overlap = []
    for w in page.get_text('words'):
        x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
        t = txt.strip()
        if t in rubrikord or paren_re.match(t):
            continue
        if min(y1, r_y1) - max(y0, r_y0) > 1.0:
            overlap.append((t, x0, y0, x1, y1))
    return rub_rect, overlap


def _namnruta_top(page):
    '''Namnrutans topp = den oversta raden i namnrutan. Pa sida 2 har
    namnrutan rubriken 'FASADRITNING' overst, som typiskt ligger i
    sidans nedre hogra fjardedel. Vi hittar FASADRITNING-forekomsten i
    namnrutan (ej storre rubrik annorstades).'''
    rects = page.search_for('FASADRITNING')
    if not rects:
        return None
    # Namnrutans FASADRITNING ligger pa hogra halvan och i nedre halvan.
    h = page.rect.height
    kandidater = [r for r in rects if r.y0 > h * 0.5]
    if not kandidater:
        return min(r.y0 for r in rects)
    return min(r.y0 for r in kandidater)


def _anmarkningar_lagsta(page):
    '''Hitta sektionen ANMARKNINGAR och returnera y1 for den lagsta ordet
    direkt under rubriken och ovanfor namnrutan.'''
    rub = page.search_for('ANM\u00c4RKNINGAR')
    if not rub:
        return None
    rub_y = rub[0].y0
    namnruta = _namnruta_top(page) or page.rect.height
    kandidater = []
    for w in page.get_text('words'):
        x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
        if y0 < rub_y - 2.0:
            continue
        if y1 > namnruta - 1.0:
            continue
        kandidater.append((y1, txt))
    if not kandidater:
        return None
    return max(y for y, _ in kandidater)


def main():
    cookie = _login_cookie()
    print('login ok')

    # (a) preview + generate + PDF-verifiering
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
    assert h > w, 'preview PNG forvantad hojd > bredd'
    print('(a1) OK: preview PNG h > w')

    print('\n=== varmup generate ===')
    varm = _generate(cookie)
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'),
                                            varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')

    print('\n=== (a) generate + /health-polling ===')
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
    assert doc.page_count == 2, 'sidor %d' % doc.page_count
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
    print('(a2) OK: 2 sidor A3 liggande')

    s1, s2 = sidor_text[0], sidor_text[1]
    assert 'FASADRITNING' in fp_text
    assert 'F-01' in s1 and 'F-02' in s2
    assert 'Lah\u00e4ll 12:9' in s1 and 'Lah\u00e4ll 12:9' in s2
    assert 'T\u00e4by kommun' in s1 and 'T\u00e4by kommun' in s2
    print('(a3-a5) OK')

    cc_pdf = _tolk_cc(fp_text)
    diff = abs(cc_pdf - float(cc_pv))
    print('PDF cc=%s preview cc=%s diff=%.4f m' % (cc_pdf, cc_pv, diff))
    assert cc_pdf is not None and diff <= 0.01
    print('(a6) OK: cc inom 0,01 m')

    m = re.search(r'Planskiss 1:\s*(\d+)', fp_text)
    assert m, 'Planskiss 1: saknas'
    skala = int(m.group(1))
    assert skala in (200, 250, 300, 400)
    print('(a7) OK: Planskiss 1:%d' % skala)

    assert 'Skorstenen under nock' in fp_text
    print('(a8) OK: Skorstenen under nock')
    if 'Not 1:' in fp_text:
        print('(a9) OK: Not 1:')
    else:
        assert 'Not 1' in fp_text
        print('(a9) OK: Not 1 (utan kolon = ratt format for nya tva-blads)')

    pngar = _rendera_pdf_alla_sidor(fp_pdf, '3_Fasadritning', dpi=120)
    print('renderat %d sidor pa 120 dpi' % len(pngar))

    # (b) kontrollplan
    print('\n=== (b) kontrollplan ===')
    doc = fitz.open(stream=kp_pdf, filetype='pdf')
    kp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_text)
    assert 'Vedspisar' not in kp_text
    assert '\u00c5kersberga' not in kp_text and 'Akersberga' not in kp_text
    assert 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler' in kp_text
    assert 'NVI 3000' in fp_text
    print('(b) OK')

    # (d) Leaflet
    print('\n=== (d) Leaflet lokal ===')
    req = urllib.request.Request(BAS + '/')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode('utf-8')
    assert '/static/vendor/leaflet/1.9.4/leaflet.js' in html
    assert 'unpkg' not in html
    print('(d1) OK: lokal leaflet, inget unpkg')

    sums = _leaflet_sha()
    for namn in sorted(sums.keys()):
        if namn == 'SHA256SUMS':
            continue
        url = BAS + '/static/vendor/leaflet/1.9.4/' + namn
        st, blob = _hamta_binary(url)
        assert st == 200
        shv = hashlib.sha256(blob).hexdigest()
        assert shv == sums[namn], '%s sha %s != %s' % (namn, shv, sums[namn])
        print('  %s %d bytes sha256 ok' % (namn, len(blob)))
    print('(d2) OK')

    # (e) blad 2 textoverlapp
    print('\n=== (e) blad 2 textoverlapp ===')
    doc = fitz.open(stream=fp_pdf, filetype='pdf')
    p2 = doc[1]
    rub_rect, over = _kolla_fasad_mot_overlapp(p2)
    print('FASAD MOT bbox: %s' % (rub_rect,))
    assert not over, 'overlapp: %s' % over
    print('(e1) OK: inga ord overlappar FASAD MOT-rubriken pa sida 2')

    namnruta_top = _namnruta_top(p2)
    anmarkningar_last = _anmarkningar_lagsta(p2)
    assert namnruta_top is not None and anmarkningar_last is not None
    marginal_pt = namnruta_top - anmarkningar_last
    marginal_mm = marginal_pt * PT_MM
    print('namnruta_top=%.2f pt, anmarkningar_sista=%.2f pt, '
          'marginal=%.2f pt = %.2f mm' % (
          namnruta_top, anmarkningar_last, marginal_pt, marginal_mm))
    assert marginal_mm >= 3.0, 'marginal %.2f mm < 3 mm' % marginal_mm
    print('(e2) OK: minst 3 mm mellan ANMARKNINGAR och namnrutan')

    assert 'taklutning angivna av s\u00f6kanden' in s2 \
        or 'taklutning angivna av sokanden' in s2, \
        'taklutning av sokanden saknas pa sida 2'
    print('(e3) OK: taklutning angivna av sokanden pa sida 2')
    doc.close()

    # (f) skorstenslistan ofiltrerad
    print('\n=== (f) skorstenslistan ===')
    vm_resp = _get_json(BAS + '/api/produkter/skorsten/varumarken', cookie)
    varumarken = vm_resp.get('varumarken', [])
    print('varumarken antal=%d' % len(varumarken))
    assert 'NVI' in varumarken, 'NVI saknas i varumarken'
    print('(f1) OK: NVI i varumarken')

    mod_resp = _get_json(
        BAS + '/api/produkter/skorsten/modeller?varumarke=NVI', cookie)
    modeller = mod_resp.get('modeller', [])
    print('NVI-modeller antal=%d' % len(modeller))
    namnmap = {m.get('visningsnamn') or m.get('modell'): m for m in modeller}
    print('NVI-modeller:', sorted(namnmap.keys()))
    t450 = namnmap.get('NVI 3000 T450')
    combi = namnmap.get('NVI 3000 T450 Combi')
    assert t450 is not None, 'NVI 3000 T450 saknas'
    assert combi is not None, 'NVI 3000 T450 Combi saknas'
    assert t450.get('has_dop') is True, 'T450 has_dop inte true: %s' % t450
    assert combi.get('has_dop') is True, 'Combi has_dop inte true: %s' % combi
    print('(f2) OK: T450 + Combi med has_dop=true')
    assert 'NVI 2000' not in namnmap, 'NVI 2000 (kandidat) ska inte finnas'
    assert 'Bastu 3000' not in namnmap, 'Bastu 3000 (kandidat) ska inte finnas'
    print('(f3) OK: NVI 2000 och Bastu 3000 saknas')
    t450_id = t450['id']
    print('T450 id=%s' % t450_id)

    # (g) generate med sk_produkt_id = NVI 3000 T450
    print('\n=== (g) generate med sk_produkt_id ===')
    res_g = _generate(cookie, rokkanal_typ='invandig', sk_produkt_id=t450_id)
    print('generate (g): status=%s tid=%.2fs' % (res_g.get('status'),
                                                   res_g.get('tid')))
    assert res_g.get('status') == 200, 'generate (g) fail: %s' % \
        res_g.get('json')
    zip_bytes_g = _hamta_zip(cookie, res_g['json'])
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_bytes_g)
    with zipfile.ZipFile(io.BytesIO(zip_bytes_g)) as zf:
        zm_g = sorted(zf.namelist())
        print('zip (g) medlemmar:', zm_g)
        skorsten_namn = [n for n in zm_g
                          if 'Prestandadeklaration_skorsten' in n]
        assert len(skorsten_namn) == 1, \
            'exakt 1 skorsten-DoP vantat, fick: %s' % skorsten_namn
        sk_pdf = zf.read(skorsten_namn[0])
        kg_pdf = zf.read(next(n for n in zm_g if n == 'kundguide.pdf'))
    with open(os.path.join(HAR, 'Prestandadeklaration_skorsten.pdf'),
              'wb') as f:
        f.write(sk_pdf)
    sha_zip = hashlib.sha256(sk_pdf).hexdigest()
    print('zip skorsten-DoP sha256=%s bytes=%d' % (sha_zip, len(sk_pdf)))

    # Verifiera mot registret via Neon
    from startklart.db import query as _db_query
    from startklart import storage as _storage
    rows = _db_query(
        "SELECT storage_key FROM dokument WHERE produkt_id = %s"
        " AND doktyp = 'dop' ORDER BY upplagd DESC LIMIT 1", (t450_id,))
    assert rows, 'inget DoP-dokument i registret for %s' % t450_id
    sk_bytes_reg = _storage.get(rows[0]['storage_key'])
    sha_reg = hashlib.sha256(sk_bytes_reg).hexdigest()
    print('registret skorsten-DoP sha256=%s bytes=%d' % (
        sha_reg, len(sk_bytes_reg)))
    assert sha_zip == sha_reg, 'sha256 skiljer: zip=%s reg=%s' % (
        sha_zip, sha_reg)
    print('(g1) OK: sha256 zip == dokument i registret')

    with open(os.path.join(HAR, 'kundguide.pdf'), 'wb') as f:
        f.write(kg_pdf)
    doc = fitz.open(stream=kg_pdf, filetype='pdf')
    kg_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'kundguide_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kg_text)
    assert 'Prestandadeklaration' in kg_text and 'skorsten' in kg_text.lower(), \
        'kundguide namner inte skorstens-DoP'
    print('(g2) OK: kundguide namner skorstens-DoP')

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
            'blad2_marginal_mm': marginal_mm,
            'nvi_modeller': sorted(namnmap.keys()),
            't450_id': t450_id,
            't450_has_dop': t450.get('has_dop'),
            'combi_has_dop': combi.get('has_dop'),
            'generate_g_tid_s': res_g.get('tid'),
            'zip_namn_g': zm_g,
            'skorsten_sha256': sha_zip,
            'registret_sha256': sha_reg,
        }, f, ensure_ascii=False, indent=2)

    print('\n=== ALLT OK ===')


if __name__ == '__main__':
    main()
