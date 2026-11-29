'''ZD punkt 3 - 498: kontroll efter deploy (requests, inget mejl).

(a) 0160 LAHALL 12:9 invandig med samma oklampade placering nara
    ostra/sodra ytterväggen som 494. POST preview -> record cc.
    POST generate -> 200; PDF 'Avstånd cc skorsten-nock' == preview
    (tolerans 0,01 m), 'Fasad mot öster', 'Skorstenen under nock',
    'Not 1:', INGEN 'över nock -'. Rendera PNG 120 dpi.
(b) kontrollplanen utan Vedspisar/Akersberga, med kallraden.
(c) /health < 1,5 s under hela genereringen.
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
    boundary = '----StartKlart498Boundary'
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


def _tolk_cc(text):
    import re
    m = re.search(r'Avst[^\n]*cc[^\n]*skorsten[^\n]*nock[^\n]*?([\d,]+)\s*m',
                  text)
    if not m:
        return None
    return float(m.group(1).replace(',', '.'))


def main():
    cookie = _login_cookie()
    print('login ok')

    print('\n=== preview: samma cc som PDF ===')
    pv = _preview(cookie)
    cc_pv = pv['meta'].get('avstand_cc_nock_m')
    print('preview avstand_cc_nock_m = %s' % cc_pv)
    assert cc_pv is not None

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
    fp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    doc = fitz.open(stream=kp_pdf, filetype='pdf')
    kp_text = '\n'.join(p.get_text() for p in doc)
    doc.close()
    with open(os.path.join(HAR, 'fasadritning_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(fp_text)
    with open(os.path.join(HAR, 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_text)

    print('\n--- fasadritning text (forsta 1200 t) ---')
    print(fp_text[:1200])

    cc_pdf = _tolk_cc(fp_text)
    print('\nPDF cc = %s' % cc_pdf)
    print('PREVIEW cc = %s' % cc_pv)
    assert cc_pdf is not None, 'hittar inte cc i PDF'
    diff = abs(cc_pdf - float(cc_pv))
    print('diff = %.4f m' % diff)
    assert diff <= 0.01, (cc_pdf, cc_pv, diff)
    print('(a1) OK: cc PDF == preview inom 0,01 m')

    assert 'Fasad mot \u00f6ster' in fp_text, 'saknar Fasad mot oster'
    print('(a2) OK: Fasad mot oster')

    assert 'Skorstenen under nock' in fp_text, 'saknar Skorstenen under nock'
    print('(a3) OK: Skorstenen under nock')

    assert 'Not 1:' in fp_text, 'saknar Not 1:'
    print('(a4) OK: Not 1:')

    assert '\u00f6ver nock -' not in fp_text, 'har over nock -'
    assert '\u00f6ver nock \u2013' not in fp_text, 'har over nock \u2013'
    print('(a5) OK: ingen over nock -')

    _rendera_pdf(fp_pdf, os.path.join(HAR, '3_Fasadritning.png'), dpi=120)
    print('3_Fasadritning.png renderad (120 dpi)')

    print('\n=== (b) kontrollplan kontroller ===')
    assert 'Vedspisar' not in kp_text, 'Vedspisar i kontrollplan'
    assert '\u00c5kersberga' not in kp_text and 'Akersberga' not in kp_text, \
        'Akersberga i kontrollplan'
    kraev = 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler'
    assert kraev in kp_text, 'kallrad saknas'
    assert 'NVI 3000' in fp_text, 'NVI 3000 saknas i fasadritning'
    print('(b) OK')

    with open(os.path.join(HAR, 'resultat.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'preview_cc': cc_pv,
            'pdf_cc': cc_pdf,
            'diff_m': diff,
            'generate_tid_s': res.get('tid'),
            'health_svar_antal': len(rena),
            'health_min_s': min(rena) if rena else -1,
            'health_max_s': max(rena) if rena else -1,
            'zip_namn': zm,
        }, f, ensure_ascii=False, indent=2)

    print('\n=== ALLT OK ===')


if __name__ == '__main__':
    main()
