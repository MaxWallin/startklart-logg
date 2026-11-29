'''646 (av): 645-rattning i produktion.

0160 LAHALL 12:9 befintlig skorsten under nock
(skorsten_y_m=1.0, befintlig_skorsten_hojd_over_tak_m=1.0, som
tests/test_fasad_befintlig_eldstad_642.py test_645):
fasadritningens PDF-text saknar 'Not 1' och 'se not 1' pa bada blad
och innehaller 'Befintlig skorsten'. Samma geometri med
rokkanal_typ=invandig: 'Not 1' finns.

Rendera F-02 befintlig till PNG och las den med Read.
'''
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
import zipfile

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from tests._pdf_hjalp import GILTIG_PDF


def _cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                             'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _build(rokkanal_typ):
    boundary = '----StartKlart646avBoundary'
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
        'placement_x': '10.34', 'placement_y': '1.71',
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
    if rokkanal_typ == 'befintlig':
        fields['befintlig_skorsten_hojd_over_tak_m'] = '1,0'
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


def _generate(cookie, rokkanal_typ):
    body, ctype = _build(rokkanal_typ)
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type', ctype)
    req.add_header('Content-Length', str(len(body)))
    req.add_header('Cookie', cookie)
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
        return r.status, time.monotonic() - t0, json.loads(data.decode('utf-8'))


def _hamta_zip(cookie, zip_rel):
    req = urllib.request.Request(BAS + '/files/' + zip_rel)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    cookie = _cookie()
    print('login ok')

    import pymupdf
    resultat = {}

    for rokkanal_typ in ('befintlig', 'invandig'):
        print('\n=== (av) generate %s (under nock) ===' % rokkanal_typ)
        st, tid, j = _generate(cookie, rokkanal_typ)
        print('(av) %s: status=%s tid=%.2fs' % (rokkanal_typ, st, tid))
        assert st == 200, '(av) %s fail: %s' % (rokkanal_typ, j)
        meta = j.get('meta', {})
        print('(av) %s meta skorsten_x_m=%s skorsten_y_m=%s' % (
            rokkanal_typ, meta.get('skorsten_x_m'), meta.get('skorsten_y_m')))
        print('(av) %s meta over_tak=%s over_nock=%s topp=%s uppfyllt=%s' % (
            rokkanal_typ, meta.get('skorsten_over_tak_m'),
            meta.get('skorsten_over_nock_m'), meta.get('skorsten_topp_m'),
            meta.get('uppfyllt_krav')))

        zb = _hamta_zip(cookie, j['zip'])
        zip_path = os.path.join(HAR, 'paket_av_%s.zip' % rokkanal_typ)
        with open(zip_path, 'wb') as f:
            f.write(zb)
        with zipfile.ZipFile(io.BytesIO(zb)) as zf:
            fnamn = next(n for n in zf.namelist() if 'Fasadritning' in n)
            fp = zf.read(fnamn)
        fp_path = os.path.join(HAR, '3_Fasadritning_av_%s.pdf' % rokkanal_typ)
        with open(fp_path, 'wb') as f:
            f.write(fp)
        doc = pymupdf.open(stream=fp, filetype='pdf')
        assert doc.page_count == 2, '(av) %s sidor=%d' % (rokkanal_typ,
                                                           doc.page_count)
        sidor_text = [p.get_text() for p in doc]

        under_nock_na = any('Skorstenen under nock' in t for t in sidor_text)
        print('(av) %s under nock-text pa nagot blad: %s' % (
            rokkanal_typ, under_nock_na))

        if rokkanal_typ == 'befintlig':
            for i, t in enumerate(sidor_text):
                assert 'Not 1' not in t, \
                    '(av) befintlig blad %d har "Not 1": %r' \
                    % (i + 1, t[:400])
                assert 'se not 1' not in t, \
                    '(av) befintlig blad %d har "se not 1": %r' \
                    % (i + 1, t[:400])
                assert 'Befintlig skorsten' in t, \
                    '(av) befintlig blad %d saknar "Befintlig skorsten": %r' \
                    % (i + 1, t[:400])
            assert under_nock_na, \
                '(av) befintlig skall vara under nock (annars prover testet ' \
                'inte 645-rattningen)'
            print('(av) befintlig OK: saknar "Not 1"/"se not 1", har '
                  '"Befintlig skorsten", under nock')
            pix = doc[1].get_pixmap(dpi=120)
            png_path = os.path.join(HAR,
                                     '3_Fasadritning_av_befintlig_sida2.png')
            pix.save(png_path)
            resultat['befintlig'] = {
                'status': st, 'tid': tid, 'png': png_path,
                'under_nock': under_nock_na,
                'meta': {k: meta.get(k) for k in (
                    'skorsten_x_m', 'skorsten_y_m',
                    'skorsten_over_tak_m', 'skorsten_over_nock_m',
                    'skorsten_topp_m', 'uppfyllt_krav')},
            }
        else:
            har_not1 = any('Not 1' in t for t in sidor_text)
            assert har_not1, \
                '(av) invandig under nock saknar "Not 1": t1=%r t2=%r' \
                % (sidor_text[0][:400], sidor_text[1][:400])
            print('(av) invandig OK: "Not 1" finns pa minst ett blad')
            resultat['invandig'] = {
                'status': st, 'tid': tid, 'har_not1': har_not1,
                'meta': {k: meta.get(k) for k in (
                    'skorsten_x_m', 'skorsten_y_m',
                    'skorsten_over_tak_m', 'skorsten_over_nock_m',
                    'skorsten_topp_m', 'uppfyllt_krav')},
            }
        doc.close()

    with open(os.path.join(HAR, 'av_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)

    print('\n=== (av) klart ===')


if __name__ == '__main__':
    main()
