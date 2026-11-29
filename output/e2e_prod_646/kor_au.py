'''644b (au): generate 0160 LAHALL 12:9 med rokkanal_typ=befintlig och =invandig.

Krav:
- Fasadritningens PDF-text innehaller "Eldstad" och "befintlig, schematisk"
  pa bada bladen for rokkanal_typ=befintlig.
- Samma med rokkanal_typ=invandig: "invandig, schematisk" finns.
- Rendera F-02 befintlig till PNG och las den med Read.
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

NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'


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
    boundary = '----StartKlart644auBoundary'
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
        'skorsten_over_nock_m': '1,0',
    }
    if rokkanal_typ == 'befintlig':
        fields['befintlig_skorsten_hojd_over_tak_m'] = '1,0'
        del fields['skorsten_over_nock_m']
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

    import fitz
    resultat = {}

    for rokkanal_typ in ('befintlig', 'invandig'):
        print('\n=== (au) generate %s ===' % rokkanal_typ)
        st, tid, j = _generate(cookie, rokkanal_typ)
        print('(au) %s: status=%s tid=%.2fs' % (rokkanal_typ, st, tid))
        assert st == 200, '(au) %s fail: %s' % (rokkanal_typ, j)
        zb = _hamta_zip(cookie, j['zip'])
        zip_path = os.path.join(HAR, 'paket_au_%s.zip' % rokkanal_typ)
        with open(zip_path, 'wb') as f:
            f.write(zb)
        with zipfile.ZipFile(io.BytesIO(zb)) as zf:
            fnamn = next(n for n in zf.namelist() if 'Fasadritning' in n)
            fp = zf.read(fnamn)
        fp_path = os.path.join(HAR, '3_Fasadritning_au_%s.pdf' % rokkanal_typ)
        with open(fp_path, 'wb') as f:
            f.write(fp)
        doc = fitz.open(stream=fp, filetype='pdf')
        assert doc.page_count == 2, '(au) %s sidor=%d' % (rokkanal_typ,
                                                           doc.page_count)
        sidor_text = [p.get_text() for p in doc]

        text_png = None
        for i, sida_text in enumerate(sidor_text):
            assert 'Eldstad' in sida_text, \
                '(au) %s blad %d saknar "Eldstad"' % (rokkanal_typ, i + 1)

        if rokkanal_typ == 'befintlig':
            for i, sida_text in enumerate(sidor_text):
                assert 'befintlig, sch' in sida_text, \
                    '(au) %s blad %d saknar "befintlig, sch...": utdrag=%r' \
                    % (rokkanal_typ, i + 1, sida_text[:400])
            print('(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa'
                  ' bada blad')
            pix = doc[1].get_pixmap(dpi=120)
            text_png = os.path.join(HAR,
                                     '3_Fasadritning_au_befintlig_sida2.png')
            pix.save(text_png)
        else:
            har_text = any('inv\u00e4ndig, sch' in t for t in sidor_text)
            assert har_text, \
                '(au) invandig: "invandig, schematisk" saknas: %r' \
                % (sidor_text[0][:400], )
            print('(au) invandig OK: "Eldstad" och "invandig, schematisk" finns')
        doc.close()
        resultat[rokkanal_typ] = {
            'status': st,
            'tid': tid,
            'png_befintlig_f02': text_png,
        }

    with open(os.path.join(HAR, 'au_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)

    print('\n=== (au) klart ===')


if __name__ == '__main__':
    main()
