'''XS - kontroll efter deploy 491 (requests, inget mejl, ingen webblasare).

1. Som 446 RE punkt 1: GET / 200 + pilotruta; /api/pilot/kod fel -> 401; /api/generate/eldstad utan cookie -> 401.
2. GET /robots.txt 200 text/plain 'User-agent: *\nDisallow: /\n'; OPTIONS /health med allowed/evil Origin.
3. e2e-kod:
   (a) 0160 LAHALL 12:9 invandig med eldstaden ostra sidan -> 200;
       fasadritning 'Fasad mot oster' + skorsten pa ostra sidan;
       rendera PNG 120 dpi.
   (b) kontrollplan utan 'Vedspisar'/'Akersberga', kallrad, 'NVI 3000' i fasad.
   (c) GET skorstensregistret: NVI T450 + Combi finns (verifierade),
       Permeter 25 Bet.x + Smooth AIR finns INTE (kandidat).
   (d) parallellt /health-polling < 1.5 s.
'''
import io
import json
import os
import subprocess
import sys
import threading
import time
import urllib.request
import urllib.error
import zipfile

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from tests._pdf_hjalp import GILTIG_PDF


def _req(method, path, data=None, ctype=None, cookie=None, origin=None,
          acr_method=None):
    url = BAS + path
    req = urllib.request.Request(url, data=data, method=method)
    if ctype:
        req.add_header('Content-Type', ctype)
    if cookie:
        req.add_header('Cookie', cookie)
    if origin:
        req.add_header('Origin', origin)
    if acr_method:
        req.add_header('Access-Control-Request-Method', acr_method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
            headers = dict(r.getheaders())
            return r.status, headers, body
    except urllib.error.HTTPError as e:
        body = e.read() if hasattr(e, 'read') else b''
        headers = dict(e.headers.items()) if e.headers else {}
        return e.code, headers, body


def punkt1_och_2():
    print('=== punkt 1: GET / + /api/pilot/kod fel + /api/generate/eldstad utan cookie ===')
    sc, _, body = _req('GET', '/')
    print('GET / -> %d' % sc)
    assert sc == 200
    txt = body.decode('utf-8', 'ignore')
    assert 'pilotkod' in txt.lower() or 'pilot' in txt.lower(), 'pilotruta saknas'
    print('pilotruta finns i html')

    data = json.dumps({'kod': 'FEL-KOD-12345'}).encode('utf-8')
    sc, _, body = _req('POST', '/api/pilot/kod', data=data,
                        ctype='application/json')
    print('POST /api/pilot/kod fel kod -> %d' % sc)
    assert sc == 401, body

    body = b'kommun_kod=0160'
    sc, _, bod = _req('POST', '/api/generate/eldstad', data=body,
                       ctype='application/x-www-form-urlencoded')
    print('/api/generate/eldstad utan cookie -> %d' % sc)
    assert sc == 401

    print('\n=== punkt 2: robots.txt + CORS OPTIONS /health ===')
    sc, hdr, body = _req('GET', '/robots.txt')
    print('GET /robots.txt -> %d, Content-Type=%r' % (sc, hdr.get('content-type') or hdr.get('Content-Type')))
    print('body=%r' % body)
    assert sc == 200
    ctype = (hdr.get('content-type') or hdr.get('Content-Type') or '')
    assert 'text/plain' in ctype, ctype
    assert body == b'User-agent: *\nDisallow: /\n', body

    sc, hdr, _ = _req('OPTIONS', '/health',
                       origin='https://startklart.ai',
                       acr_method='GET')
    print('OPTIONS /health Origin=startklart.ai -> %d' % sc)
    allow = hdr.get('access-control-allow-origin') or hdr.get('Access-Control-Allow-Origin')
    print('access-control-allow-origin=%r' % allow)
    assert allow == 'https://startklart.ai', allow

    sc, hdr, _ = _req('OPTIONS', '/health',
                       origin='https://evil.example',
                       acr_method='GET')
    print('OPTIONS /health Origin=evil.example -> %d' % sc)
    allow = hdr.get('access-control-allow-origin') or hdr.get('Access-Control-Allow-Origin')
    print('access-control-allow-origin=%r' % allow)
    assert not allow, allow


def _login_cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _build_form_body(placement_x, placement_y, rokkanal_typ='invandig',
                      rokkanal_position='0.5', befintlig_hojd=None):
    boundary = '----StartKlart491Boundary'
    buf = io.BytesIO()

    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)

    fields = {
        'kommun_kod': '0160', 'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': rokkanal_typ,
        'rokkanal_position': rokkanal_position,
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
        'takform': 'sadeltak', 'vagghojd_m': '2,5',
        'taklutning_grader': '27', 'skorsten_over_nock_m': '1,0',
    }
    if befintlig_hojd is not None:
        fields['befintlig_skorsten_hojd_over_tak_m'] = str(befintlig_hojd)
    for k, v in fields.items():
        w('--' + boundary + '\r\n')
        w('Content-Disposition: form-data; name="%s"\r\n\r\n' % k)
        w(str(v) + '\r\n')
    w('--' + boundary + '\r\n')
    w('Content-Disposition: form-data; name="dop_eldstad"; filename="dop.pdf"\r\n')
    w('Content-Type: application/pdf\r\n\r\n')
    w(GILTIG_PDF)
    w('\r\n--' + boundary + '--\r\n')
    return buf.getvalue(), 'multipart/form-data; boundary=' + boundary


def _generate(cookie, placement_x, placement_y, resultat=None):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(placement_x, placement_y)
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


def _rendera_pdf(pdf_bytes, out_png, dpi=120):
    tmp_pdf = out_png + '.tmp.pdf'
    with open(tmp_pdf, 'wb') as f:
        f.write(pdf_bytes)
    try:
        subprocess.run(['pdftoppm', '-r', str(dpi), '-png',
                        tmp_pdf, out_png + '.stub'], check=True)
        stubs = [p for p in os.listdir(os.path.dirname(out_png))
                 if p.startswith(os.path.basename(out_png) + '.stub')]
        if stubs:
            stubs.sort()
            src = os.path.join(os.path.dirname(out_png), stubs[0])
            os.replace(src, out_png)
    except Exception as e:
        print('pdftoppm fel: %s - provar pymupdf' % e)
        try:
            import fitz
            doc = fitz.open(tmp_pdf)
            pix = doc[0].get_pixmap(dpi=dpi)
            pix.save(out_png)
            doc.close()
        except Exception as e2:
            print('pymupdf fel: %s' % e2)
    finally:
        if os.path.exists(tmp_pdf):
            os.remove(tmp_pdf)


def punkt3_abd(cookie):
    print('\n=== punkt 3 (a)+(b)+(d) generera 0160 invandig ostra sidan + /health ===')
    # Varm upp
    varm = _generate(cookie, '7.30', '6.84')
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'), varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')
    # Nu matning + /health
    res = {}
    tider = []
    stop_evt = threading.Event()
    th_h = threading.Thread(target=_poll_health, args=(stop_evt, tider),
                            daemon=True)
    th_g = threading.Thread(target=_generate,
                             args=(cookie, '7.30', '6.84', res))
    th_h.start()
    th_g.start()
    th_g.join()
    stop_evt.set()
    th_h.join(timeout=3)
    print('generering: status=%s tid=%.2fs' % (res.get('status'),
                                                res.get('tid')))
    assert res.get('status') == 200, 'generering fail: %s' % res.get('json')
    rena = [t for t in tider if t >= 0]
    print('%d /health-svar; min=%.3fs max=%.3fs' % (
        len(rena), min(rena) if rena else -1, max(rena) if rena else -1))
    assert rena, 'inga /health-svar'
    assert max(rena) < 1.5, '/health blockerades: max=%.3fs' % max(rena)
    # Hamta zip + extrahera fasad + kontrollplan
    zip_bytes = _hamta_zip(cookie, res['json'])
    with open(os.path.join(HAR, 'paket_a.zip'), 'wb') as f:
        f.write(zip_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        zm = sorted(zf.namelist())
        print('zip-medlemmar:', zm)
        namn_kp = next(n for n in zm if 'Kontrollplan' in n)
        namn_fp = next((n for n in zm if 'Fasadritning' in n), None)
        kp_pdf = zf.read(namn_kp)
        fp_pdf = zf.read(namn_fp) if namn_fp else None
    with open(os.path.join(HAR, 'kontrollplan.pdf'), 'wb') as f:
        f.write(kp_pdf)
    if fp_pdf:
        with open(os.path.join(HAR, 'fasadritning.pdf'), 'wb') as f:
            f.write(fp_pdf)
    # Extrahera text fran fasadritning
    fp_text = None
    kp_text = None
    try:
        import fitz
        doc = fitz.open(stream=fp_pdf, filetype='pdf')
        fp_text = '\n'.join(p.get_text() for p in doc)
        doc.close()
        doc = fitz.open(stream=kp_pdf, filetype='pdf')
        kp_text = '\n'.join(p.get_text() for p in doc)
        doc.close()
    except Exception as e:
        print('fitz fel: %s' % e)
        from pdfminer.high_level import extract_text
        fp_text = extract_text(io.BytesIO(fp_pdf))
        kp_text = extract_text(io.BytesIO(kp_pdf))
    with open(os.path.join(HAR, 'fasadritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_text or '')
    with open(os.path.join(HAR, 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_text or '')
    print('fasadritning (forsta 500 t):', repr((fp_text or '')[:500]))
    # (a) fasad mot oster, inte vaster
    assert 'Fasad mot \u00f6ster' in (fp_text or ''), 'saknar Fasad mot oster'
    assert 'Fasad mot v\u00e4ster' not in (fp_text or ''), 'har Fasad mot vaster'
    # (b) kontrollplan: ingen Vedspisar/Akersberga, kallrad; fasad: NVI 3000
    assert 'Vedspisar' not in (kp_text or ''), 'Vedspisar i kontrollplan'
    assert '\u00c5kersberga' not in (kp_text or '') and 'Akersberga' not in (kp_text or ''), 'Akersberga i kontrollplan'
    kraev = 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler'
    assert kraev in (kp_text or ''), 'kallrad saknas: ' + kraev
    assert 'NVI 3000' in (fp_text or ''), 'NVI 3000 saknas i fasadritning'
    # Rendera fasad till PNG 120 dpi
    _rendera_pdf(fp_pdf, os.path.join(HAR, 'fasadritning.png'), dpi=120)
    print('fasadritning.png skriven')
    print('(a) OK: Fasad mot oster + skorsten pa ostra sidan (visuell kontroll via Read)')


def punkt3_c(cookie):
    print('\n=== punkt 3 (c) skorstensregister GET ===')
    req = urllib.request.Request(BAS + '/api/produkter/skorsten/modeller?varumarke=NVI')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode('utf-8'))
    modeller_lista = data.get('modeller', []) if isinstance(data, dict) else data
    print('NVI modeller: %d' % len(modeller_lista))
    modeller = [p.get('modell', '') + '/' + p.get('visningsnamn', '') for p in modeller_lista]
    print('NVI modeller: %s' % modeller[:10])
    full_nvi = ' | '.join(modeller)
    assert 'NVI 3000 T450' in full_nvi and 'Combi' in full_nvi, 'saknar NVI 3000 T450/Combi: %s' % full_nvi
    req = urllib.request.Request(BAS + '/api/produkter/skorsten/modeller?varumarke=Schiedel')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        sch_data = json.loads(r.read().decode('utf-8'))
    sch = sch_data.get('modeller', []) if isinstance(sch_data, dict) else sch_data
    modeller_s = [p.get('modell', '') + '/' + p.get('visningsnamn', '') for p in sch]
    print('Schiedel modeller: %d' % len(sch))
    print('Schiedel modeller: %s' % modeller_s[:30])
    full_s = ' | '.join(modeller_s)
    # Permeter 25 Bet.x: INTE finnas
    assert 'PERMETER 25' not in full_s and 'Bet.' not in full_s, 'Permeter 25 Bet.x i registret: %s' % full_s
    # SMOOTH AIR: INTE finnas
    assert 'SMOOTH AIR' not in full_s, 'Smooth AIR i registret: %s' % full_s
    # SMOOTH (utan AIR) 130-200 ska finnas (verifierade)
    assert 'PERMETER SMOOTH 150' in full_s, 'Smooth 150 saknas'
    print('(c) OK')


def main():
    punkt1_och_2()
    cookie = _login_cookie()
    print('login ok')
    punkt3_abd(cookie)
    punkt3_c(cookie)
    print('\n=== ALLT OK ===')


if __name__ == '__main__':
    main()
