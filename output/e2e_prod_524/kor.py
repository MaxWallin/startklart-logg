'''ADF - 524: kontroll efter deploy (requests, inget mejl).

Bygger pa 508b kor.py med (a)-(d), adderar (e)-(h) enligt spec 524.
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
                      rokkanal_typ='invandig'):
    boundary = '----StartKlart524Boundary'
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
    w('\r\n--' + boundary + '--\r\n')
    return buf.getvalue(), 'multipart/form-data; boundary=' + boundary


def _generate(cookie, resultat=None, sk_produkt_id=None):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(_PX, _PY, sk_produkt_id=sk_produkt_id)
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


def _hamta_binary(url, cookie=None):
    req = urllib.request.Request(url)
    if cookie:
        req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read()


def _get(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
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
    sidor_blocks = []
    for i, p in enumerate(doc):
        br_mm = p.rect.width * PT_MM
        hj_mm = p.rect.height * PT_MM
        print('sida %d: %.2f x %.2f mm' % (i + 1, br_mm, hj_mm))
        assert abs(br_mm - A3_B) <= 1.0, 'sida %d bredd %.2f' % (i + 1, br_mm)
        assert abs(hj_mm - A3_H) <= 1.0, 'sida %d hojd %.2f' % (i + 1, hj_mm)
        sidor_text.append(p.get_text())
        sidor_blocks.append(p.get_text('dict'))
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
    print('(a5) OK: Lahall 12:9 och Taby kommun i namnrutan')

    cc_pdf = _tolk_cc(fp_text)
    print('PDF cc = %s; PREVIEW cc = %s' % (cc_pdf, cc_pv))
    assert cc_pdf is not None, 'hittar inte cc i PDF'
    diff = abs(cc_pdf - float(cc_pv))
    print('diff = %.4f m' % diff)
    assert diff <= 0.01, (cc_pdf, cc_pv, diff)
    print('(a6) OK: cc PDF == preview inom 0,01 m')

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
        print('(a9) OK: "Not 1" utan kolon (ratt format enligt 524-spec)')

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
    assert '\u00c5kersberga' not in kp_text, 'Akersberga i kontrollplan'
    kraev = 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler'
    assert kraev in kp_text, 'kallrad saknas'
    assert 'NVI 3000' in fp_text, 'NVI 3000 saknas i fasadritning'
    print('(b) OK')

    print('\n=== (e) sida 2: FASAD MOT, ANMARKNINGAR, taklutning sokanden ===')
    # (e) sida 2 mer detaljerat
    b2 = sidor_blocks[1]
    rader = []
    for blk in b2.get('blocks', []):
        if blk.get('type') != 0:
            continue
        for ln in blk.get('lines', []):
            txt = ''.join(sp.get('text', '') for sp in ln.get('spans', []))
            if not txt.strip():
                continue
            bbox = ln.get('bbox')
            rader.append({'txt': txt, 'bbox': bbox})
    # 'FASAD MOT' och vilka rader den overlappar
    fasadmot_rader = [r for r in rader if 'FASAD MOT' in r['txt']]
    assert fasadmot_rader, 'FASAD MOT saknas pa sida 2'
    fm = fasadmot_rader[0]
    print('FASAD MOT bbox = %s txt=%r' % (fm['bbox'], fm['txt']))
    def _overlap_y(a, b):
        return not (a[3] <= b[1] or b[3] <= a[1])
    def _overlap_x(a, b):
        return not (a[2] <= b[0] or b[2] <= a[0])
    kollision = []
    for r in rader:
        if r is fm:
            continue
        if _overlap_y(fm['bbox'], r['bbox']) and _overlap_x(fm['bbox'], r['bbox']):
            kollision.append(r)
    if kollision:
        for k in kollision:
            print('  OVERLAP:', k['txt'], k['bbox'])
    assert not kollision, 'FASAD MOT overlappar: %s' % \
        [k['txt'] for k in kollision]
    print('(e1) OK: FASAD MOT overlappar inga andra textrader')

    # ANMARKNINGAR lagsta rad min 3 mm ovanfor namnrutan
    # Hitta namnrutans ytterkant ur drawings (stor rect, w > 400, y > 600).
    doc2 = fitz.open(stream=fp_pdf, filetype='pdf')
    sida2 = doc2[1]
    namnruta_rect = None
    for d in sida2.get_drawings():
        rect = d.get('rect')
        if rect and rect.width > 400 and rect.height > 100 and rect.y0 > 600:
            if namnruta_rect is None or rect.y0 < namnruta_rect.y0:
                namnruta_rect = rect
    doc2.close()
    assert namnruta_rect is not None, 'namnrutans rect ej funnen'
    namnruta_top = namnruta_rect.y0
    print('namnruta rect y0=%.2f x0=%.2f x1=%.2f' % (
        namnruta_top, namnruta_rect.x0, namnruta_rect.x1))

    anm_idx = None
    for i, r in enumerate(rader):
        if 'ANM\u00c4RKNINGAR' in r['txt'] or 'ANMARKNINGAR' in r['txt']:
            anm_idx = i
            break
    assert anm_idx is not None, 'ANMARKNINGAR saknas pa sida 2'
    # ANMARKNINGAR-sektionen: text i samma x-kolumn som rubriken, under rubriken,
    # och ovanfor namnrutan.
    anm_bbox = rader[anm_idx]['bbox']
    anm_x_min = anm_bbox[0] - 5
    anm_sektion = [
        r for r in rader
        if r['bbox'][1] >= anm_bbox[1]
        and r['bbox'][3] <= namnruta_top
        and r['bbox'][0] >= anm_x_min
    ]
    assert anm_sektion, 'ANMARKNINGAR-sektionen tom'
    lagst_r = max(anm_sektion, key=lambda rr: rr['bbox'][3])
    lagst_y = lagst_r['bbox'][3]
    lagst_txt = lagst_r['txt']
    marg_mm = (namnruta_top - lagst_y) * PT_MM
    print('ANMARKNINGAR lagst=%r y_bottom=%.2f, namnruta_top=%.2f -> %.2f mm' %
          (lagst_txt, lagst_y, namnruta_top, marg_mm))
    assert marg_mm >= 3.0, 'ANMARKNINGAR for nara namnrutan: %.2f mm' % marg_mm
    print('(e2) OK: lagsta ANMARKNINGAR-rad min 3 mm ovanfor namnrutan (%.2f mm)' % marg_mm)

    assert 'taklutning angivna av s\u00f6kanden' in s2, \
        'taklutning angivna av sökanden saknas pa sida 2'
    print('(e3) OK: taklutning angivna av sokanden pa sida 2')

    print('\n=== (f) skorstenslista NVI ===')
    s1, b1 = _get(BAS + '/api/produkter/skorsten/varumarken', cookie)
    assert s1 == 200
    vj = json.loads(b1.decode('utf-8'))
    print('skorsten/varumarken:', vj)
    # vj kan vara lista eller dict - se till att NVI finns
    vm_lista = vj if isinstance(vj, list) else vj.get('varumarken', [])
    namn = [v if isinstance(v, str) else v.get('varumarke') for v in vm_lista]
    assert 'NVI' in namn, 'NVI saknas i varumarken: %s' % namn
    print('(f1) OK: NVI finns i varumarken')

    s2, b2 = _get(BAS + '/api/produkter/skorsten/modeller?varumarke=NVI', cookie)
    assert s2 == 200
    mj = json.loads(b2.decode('utf-8'))
    print('skorsten/modeller NVI:', json.dumps(mj, ensure_ascii=False)[:500])
    mod_lista = mj if isinstance(mj, list) else mj.get('modeller', [])
    mod_namn = []
    for m in mod_lista:
        if isinstance(m, dict):
            mod_namn.append(m.get('modell'))
        else:
            mod_namn.append(m)
    mod_namn_set = set(mod_namn)
    print('modeller:', sorted(mod_namn_set))
    assert mod_namn_set == {'NVI 3000', 'NVI 3000 Combi'}, \
        'Oknt NVI-modellset: %s' % mod_namn_set
    print('(f2) OK: NVI 3000 och NVI 3000 Combi, inga andra modeller')
    # has_dop true pa bada
    for m in mod_lista:
        if isinstance(m, dict):
            assert m.get('has_dop') is True, 'has_dop ej true for %s' % m
    print('(f3) OK: has_dop true for alla NVI-modeller')
    # Ingen kandidat (NVI 2000, Bastu 3000)
    for kandidat in ('NVI 2000', 'Bastu 3000'):
        assert kandidat not in mod_namn_set, 'kandidat %s lackte' % kandidat
    print('(f4) OK: inga kandidat-modeller')

    print('\n=== (g) generate med sk_produkt_id = NVI 3000 ===')
    res2 = _generate(cookie, sk_produkt_id=NVI3000_ID)
    print('generate (g): status=%s tid=%.2fs' % (res2.get('status'),
                                                   res2.get('tid')))
    assert res2.get('status') == 200, 'generate (g) fail: %s' % res2.get('json')
    zip_g_bytes = _hamta_zip(cookie, res2['json'])
    with open(os.path.join(HAR, 'paket_g.zip'), 'wb') as f:
        f.write(zip_g_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_g_bytes)) as zf:
        zm2 = sorted(zf.namelist())
        print('zip_g-medlemmar:', zm2)
        namn_dop_sk = next((n for n in zm2 if 'Prestandadeklaration_skorsten' in n), None)
        assert namn_dop_sk, 'DoP skorsten saknas i zip: %s' % zm2
        dop_sk_bytes = zf.read(namn_dop_sk)
        namn_kg = next(n for n in zm2 if 'undguide' in n or 'Kundguide' in n)
        kg_bytes = zf.read(namn_kg)
    sha_zip = hashlib.sha256(dop_sk_bytes).hexdigest()
    print('DoP skorsten i zip sha256 =', sha_zip)
    print('(g1) OK: *_Prestandadeklaration_skorsten.pdf i zip')

    doc_kg = fitz.open(stream=kg_bytes, filetype='pdf')
    kg_text = '\n'.join(p.get_text() for p in doc_kg)
    doc_kg.close()
    assert 'Prestandadeklaration_skorsten' in kg_text, \
        'kundguiden namner inte skorsten-DoP:en'
    print('(g2) OK: kundguiden namner Prestandadeklaration_skorsten.pdf')

    with open(os.path.join(HAR, 'dop_skorsten.pdf'), 'wb') as f:
        f.write(dop_sk_bytes)
    print('(g3) kommer verifiera sha256 mot registret via SELECT i efterskedet')

    print('\n=== (h) HTML ?v=20261113b och eldstad.js ===')
    st_h, body_h = _get(BAS + '/', cookie)
    assert st_h == 200
    html = body_h.decode('utf-8')
    # Alla script/link ?v= ska vara 20261113b
    vs = re.findall(r"['\"]+(?:[^'\"]*\.(?:js|css))\?v=([^'\"&]+)['\"]+", html)
    print('alla ?v=-varden i HTML:', sorted(set(vs)))
    assert all(v == '20261113b' for v in vs), 'blandade ?v= versioner: %s' % set(vs)
    print('(h1) OK: alla script/link ?v=20261113b')

    st_e, body_e = _get(BAS + '/js/eldstad.js?v=20261113b', cookie)
    assert st_e == 200
    js = body_e.decode('utf-8')
    assert 'bifoga en konstruktionshandling till din ans' in js, \
        'konstruktionshandling-text saknas'
    assert "if (_KUNDFLODE === true) { sec.style.display = " in js, \
        '_KUNDFLODE-logik saknas'
    assert '_skToggleDop(!mod.has_dop)' in js, \
        '_skToggleDop-rad saknas'
    print('(h2) OK: eldstad.js innehaller alla 522-markorer')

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
            'zip_g_namn': zm2,
            'planskiss_skala': skala,
            'nvi_modeller': sorted(mod_namn_set),
            'dop_skorsten_sha256_zip': sha_zip,
            'cache_version': '20261113b',
            'anm_marg_mm': marg_mm,
        }, f, ensure_ascii=False, indent=2)

    print('\n=== (a)-(h) ALLT OK ===')


if __name__ == '__main__':
    main()
