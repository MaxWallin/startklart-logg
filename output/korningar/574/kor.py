'''574: generera eldstadspaket for Lahall 12:9 och Jarven 3.

Verifierar att planritningen alltid levereras som PDF (auto-skala) och
att den roda streckade cirkeln samt den inflyttade Innervagg-etiketten
ar borta.
'''
import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
import zipfile

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..', '..'))

from tests._pdf_hjalp import GILTIG_PDF

BAS = 'http://127.0.0.1:8000'
NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'
BILDER = os.path.join(HAR, 'bilder')

FALL = [
    {
        'namn': 'LAHALL_innervagg',
        'kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9',
        'placement_x': '6.2', 'placement_y': '4.3',
        'innervagg_finns': 'ja', 'innervagg_sidor': 'hoger',
        'innervagg_avstand_m': '{"hoger": 0.60}',
        'innervagg_brannbar': 'ja',
    },
    {
        'namn': 'LAHALL_genomforing',
        'kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9',
        'placement_x': '6.2', 'placement_y': '2.5',
        'genomforing_y': '1.0',
    },
    {
        'namn': 'JARVEN',
        'kod': '0186', 'trakt': 'J\u00c4RVEN', 'block': '', 'enhet': '3',
        'placement_x': '8.73', 'placement_y': '12.37',
    },
]


def _multipart(fall):
    boundary = '----StartKlart574Boundary'
    buf = io.BytesIO()

    def w(b):
        if isinstance(b, str):
            b = b.encode('utf-8')
        buf.write(b)

    fields = {
        'kommun_kod': fall['kod'],
        'trakt': fall['trakt'],
        'block': fall['block'],
        'enhet': fall['enhet'],
        'in_detaljplan': 'true',
        'eldstad_typ': 'braskamin',
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig',
        'rokkanal_position': '0.5',
        'placement_x': fall['placement_x'],
        'placement_y': fall['placement_y'],
        'tillverkare': 'Testtillverkare',
        'modell': 'Testmodell',
        'typ': 'braskamin',
        'effekt_kw': '7.0',
        'rokror_diameter_mm': '150',
        'rokgas_temp_c': '300',
        'verkningsgrad': '82',
        'vikt_kg': '150',
        'sk_produkt_id': NVI3000_ID,
        'montor_firma': 'Testfirma AB',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'atgard': 'installation',
        'eldstad_typer': 'braskamin',
        'takform': 'sadeltak',
        'vagghojd_m': '2,7',
        'taklutning_grader': '27',
        'nockhojd_m': '4,92',
        'skorsten_bredd_m': '0,25',
    }
    if 'innervagg_finns' in fall:
        fields['innervagg_finns'] = fall['innervagg_finns']
        fields['innervagg_sidor'] = fall['innervagg_sidor']
        fields['innervagg_avstand_m'] = fall['innervagg_avstand_m']
        fields['innervagg_brannbar'] = fall['innervagg_brannbar']
    if 'genomforing_y' in fall:
        fields['genomforing_x'] = fall['placement_x']
        fields['genomforing_y'] = fall['genomforing_y']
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


def _generate(fall):
    body, ctype = _multipart(fall)
    req = urllib.request.Request(BAS + '/api/generate/eldstad', data=body)
    req.add_header('Content-Type', ctype)
    req.add_header('Content-Length', str(len(body)))
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, time.monotonic() - t0, r.read()
    except urllib.error.HTTPError as e:
        try:
            raw = e.read()
        except Exception:
            raw = b''
        return e.code, time.monotonic() - t0, raw


def _hamta(url):
    if url.startswith('http'):
        full = url
    elif url.startswith('/'):
        full = BAS + url
    else:
        full = BAS + '/files/' + url
    with urllib.request.urlopen(full, timeout=120) as r:
        return r.read()


def _rendera_zip(namn, zip_bytes, out_dir, dpi=150):
    import fitz
    os.makedirs(out_dir, exist_ok=True)
    namnlista = []
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        namnlista = zf.namelist()
        for n in namnlista:
            if not n.lower().endswith('.pdf'):
                continue
            pdf_bytes = zf.read(n)
            base = os.path.splitext(os.path.basename(n))[0]
            doc = fitz.open(stream=pdf_bytes, filetype='pdf')
            for i, page in enumerate(doc):
                pix = page.get_pixmap(dpi=dpi)
                ut = os.path.join(out_dir, '%s_%s_sida%d.png'
                                  % (namn, base, i + 1))
                pix.save(ut)
            doc.close()
    return namnlista


def main():
    os.makedirs(BILDER, exist_ok=True)
    rapport = {}
    for fall in FALL:
        namn = fall['namn']
        print('\n== %s (%s %s %s %s) ==' % (namn, fall['kod'], fall['trakt'],
                                             fall['block'], fall['enhet']))
        status, tid, data = _generate(fall)
        print('  status=%d tid=%.1fs' % (status, tid))
        res = {'status': status, 'tid': round(tid, 2)}
        if status != 200:
            try:
                res['body'] = data.decode('utf-8', errors='replace')[:600]
            except Exception:
                res['body'] = repr(data[:200])
            print('  FEL:', res['body'])
            rapport[namn] = res
            continue
        try:
            j = json.loads(data.decode('utf-8'))
        except Exception as e:
            print('  json-fel:', e)
            rapport[namn] = res
            continue
        zip_url = (j.get('etjanst') or {}).get('zip_url') \
                  or j.get('zip_url') or j.get('zip')
        if not zip_url:
            res['json_keys'] = sorted(j.keys())
            rapport[namn] = res
            continue
        print('  zip_url:', zip_url)
        zip_bytes = _hamta(zip_url)
        namnlista = _rendera_zip(namn, zip_bytes, BILDER)
        res['zip_url'] = zip_url
        res['zip_filer'] = namnlista
        print('  zip-filer:', namnlista)
        rapport[namn] = res
    with open(os.path.join(HAR, 'resultat.json'), 'w',
               encoding='utf-8') as fh:
        json.dump(rapport, fh, ensure_ascii=False, indent=2)
    print('\nKLAR.')


if __name__ == '__main__':
    main()
