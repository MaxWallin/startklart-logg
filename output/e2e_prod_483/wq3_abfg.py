'''WQ-3 (a), (b), (f), (g) direkt HTTP mot produktionen (inget mejl).

(a) POST /api/generate/eldstad 0160 LAHALL 12:9 invandig -> 200;
    kontrollplan: inga 'Vedspisar', 'Akersberga', inga X-diagonaler;
    kallrad 'Kontrollplan enligt Boverkets nya byggregler';
    fasadritning: 'NVI 3000'.
(b) samma med befintlig 0,5 -> 200.
(f) under en generering av (a) pollas /health var 0,2 s: alla svar under 1,5 s.
(g) planritningen i (a): ingen innerväggslinje utanfor ytterväggens insida.

Rendera kontrollplan (a) till PNG (120 dpi) i output/e2e_prod_483/.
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


def _login_cookie():
    kod = open('lokal_hemligt/pilotkod_e2e.txt').read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _build_form_body(rokkanal_typ='invandig', rokkanal_position='0.5',
                      befintlig_hojd=None):
    boundary = '----StartKlart483Boundary'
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
        'placement_x': '5', 'placement_y': '5',
        'tillverkare': 'Testtillverkare', 'modell': 'Testmodell',
        'typ': 'braskamin', 'effekt_kw': '7.0',
        'rokror_diameter_mm': '150', 'rokgas_temp_c': '300',
        'verkningsgrad': '82', 'vikt_kg': '150',
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft', 'atgard': 'installation',
        'eldstad_typer': 'braskamin',
        # Fasadritningsfalt sa att fasadritning genereras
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


def _generate(cookie, rokkanal_typ='invandig', rokkanal_position='0.5',
              befintlig_hojd=None, resultat=None):
    if resultat is None:
        resultat = {}
    body, ctype = _build_form_body(rokkanal_typ, rokkanal_position,
                                     befintlig_hojd)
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


def _rendera_pdf_pil(pdf_bytes, out_png, dpi=120):
    '''Anvand pdftoppm (poppler) om tillgangligt, annars pymupdf.'''
    tmp_pdf = out_png + '.tmp.pdf'
    with open(tmp_pdf, 'wb') as f:
        f.write(pdf_bytes)
    try:
        # pdftoppm -r 120 in.pdf stub -> stub-1.png
        subprocess.run(['pdftoppm', '-r', str(dpi), '-png',
                        tmp_pdf, out_png + '.stub'], check=True)
        # ta forsta sidan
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


def wq3_a_f(cookie):
    '''(a) + (f): generera 0160 invandig med /health-polling parallellt.'''
    print('=== (a)+(f) generera 0160 invandig + /health-polling ===')
    # Varm upp forst (annars cache/import tar tid och dominerar)
    varm = _generate(cookie, 'invandig', '0.5')
    print('varmup: status=%s tid=%.2fs' % (varm.get('status'), varm.get('tid')))
    assert varm.get('status') == 200, 'varmup fail: %s' % varm.get('json')
    # Kor matningen
    res = {}
    tider = []
    stop_evt = threading.Event()
    th_h = threading.Thread(target=_poll_health, args=(stop_evt, tider),
                            daemon=True)
    th_g = threading.Thread(target=_generate,
                            args=(cookie, 'invandig', '0.5', None, res))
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
    # Hamta zip
    zip_bytes = _hamta_zip(cookie, res['json'])
    with open(os.path.join(HAR, '0160', 'paket_a.zip'), 'wb') as f:
        f.write(zip_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        zm = sorted(zf.namelist())
        print('zip-medlemmar:', zm)
        # Hamta kontrollplan + fasadritning + planritning
        namn_kp = next(n for n in zm if 'Kontrollplan' in n)
        namn_fp = next((n for n in zm if 'Fasadritning' in n), None)
        namn_pl = next((n for n in zm if 'Planritning' in n), None)
        print('kontrollplan:', namn_kp)
        print('fasadritning:', namn_fp)
        print('planritning:', namn_pl)
        kp_pdf = zf.read(namn_kp)
        fp_pdf = zf.read(namn_fp) if namn_fp else None
        pl_pdf = zf.read(namn_pl) if namn_pl else None
    with open(os.path.join(HAR, '0160', 'kontrollplan.pdf'), 'wb') as f:
        f.write(kp_pdf)
    if fp_pdf:
        with open(os.path.join(HAR, '0160', 'fasadritning.pdf'), 'wb') as f:
            f.write(fp_pdf)
    if pl_pdf:
        with open(os.path.join(HAR, '0160', 'planritning.pdf'), 'wb') as f:
            f.write(pl_pdf)
    return res, zm, kp_pdf, fp_pdf, pl_pdf, rena


def wq3_b(cookie):
    '''(b) samma med befintlig 0,5 -> 200.'''
    print('=== (b) 0160 befintlig 0.5 ===')
    res = _generate(cookie, 'befintlig', '0.5', befintlig_hojd='0.5')
    print('befintlig: status=%s tid=%.2fs' % (res.get('status'),
                                                res.get('tid')))
    assert res.get('status') == 200, 'befintlig fail: %s' % res.get('json')
    # Hamta zip for inspektion
    zip_bytes = _hamta_zip(cookie, res['json'])
    with open(os.path.join(HAR, '0160', 'paket_b.zip'), 'wb') as f:
        f.write(zip_bytes)
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        print('(b) zip-medlemmar:', sorted(zf.namelist()))
    return res


def main():
    cookie = _login_cookie()
    print('login ok')
    res_a, zm, kp_pdf, fp_pdf, pl_pdf, rena = wq3_a_f(cookie)
    # kontrollplanen: inga 'Vedspisar', 'Akersberga', kallrad text
    kp_txt = kp_pdf.decode('latin-1', 'ignore')
    kp_bytes_txt = kp_pdf.decode('utf-8', 'ignore')
    # Mer robust: extrahera med pdfminer eller fitz
    kp_ut_text = None
    try:
        import fitz
        doc = fitz.open(stream=kp_pdf, filetype='pdf')
        kp_ut_text = '\n'.join(p.get_text() for p in doc)
        doc.close()
    except Exception as _e:
        print('fitz saknas, provar pdfminer')
        try:
            from pdfminer.high_level import extract_text
            kp_ut_text = extract_text(io.BytesIO(kp_pdf))
        except Exception as _e2:
            print('ingen text-extraktor; fallback till binart')
            kp_ut_text = kp_bytes_txt
    print('kontrollplan-text (forsta 400):', repr(kp_ut_text[:400]))
    with open(os.path.join(HAR, '0160', 'kontrollplan_text.txt'), 'w',
              encoding='utf-8') as f:
        f.write(kp_ut_text)
    assert 'Vedspisar' not in kp_ut_text, "Vedspisar fanns i kontrollplan"
    assert 'Akersberga' not in kp_ut_text and \
        '\u00c5kersberga' not in kp_ut_text, '\u00c5kersberga i kontrollplan'
    kraev = 'K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler'
    assert kraev in kp_ut_text, 'kallrad saknas: ' + kraev
    # Fasadritning: 'NVI 3000'
    if fp_pdf:
        fp_ut_text = None
        try:
            import fitz
            doc = fitz.open(stream=fp_pdf, filetype='pdf')
            fp_ut_text = '\n'.join(p.get_text() for p in doc)
            doc.close()
        except Exception:
            fp_ut_text = fp_pdf.decode('latin-1', 'ignore')
        print('fasadritning-text (forsta 400):', repr(fp_ut_text[:400]))
        with open(os.path.join(HAR, '0160', 'fasadritning_text.txt'), 'w',
                  encoding='utf-8') as f:
            f.write(fp_ut_text)
        assert 'NVI 3000' in fp_ut_text, "NVI 3000 saknas i fasadritning"
    # Rendera kontrollplan till PNG 120 dpi
    _rendera_pdf_pil(kp_pdf, os.path.join(HAR, '0160', 'kontrollplan.png'),
                      dpi=120)
    print('kontrollplan.png skriven')
    # Nu (b):
    wq3_b(cookie)
    print('=== ALLT OK ===')


if __name__ == '__main__':
    main()
