'''Session 364 FQ punkt 2: planritning via /api/generate/eldstad i produktion.

Loggar in via /api/pilot/kod med e2e-koden (ur lokal_hemligt/pilotkod_e2e.txt;
innehallet skrivs aldrig). Hamtar byggnad fran /fastighet/search, bygger
formdata (samma falt som e2e_prod.py), anropar /api/generate/eldstad,
laddar ner zip:en, extraherar 2_Planritning.pdf och renderar PNG via PyMuPDF.
'''
import io
import os
import re
import sys
import zipfile

import pymupdf
import requests

_BAS = 'https://startklart.ai'
_UT = os.path.dirname(os.path.abspath(__file__))
_CONTURA_I8 = '54a0db16-be2f-4c88-b88f-0d122c5ded0d'
_KOD_FIL = os.path.abspath(os.path.join(_UT, '..', '..', 'lokal_hemligt',
                                         'pilotkod_e2e.txt'))


def _logga_in():
    with open(_KOD_FIL, 'r', encoding='utf-8') as f:
        kod = f.read().strip()
    sess = requests.Session()
    r = sess.post(_BAS + '/api/pilot/kod', json={'kod': kod}, timeout=30)
    r.raise_for_status()
    d = r.json()
    if not d.get('ok'):
        raise SystemExit('login misslyckades')
    print('login ok admin=%s' % d.get('admin'))
    return sess


def _hamta_byggnad(sess, kommun_kod, trakt, block, enhet):
    r = sess.post(_BAS + '/fastighet/search',
                   json={'kommun_kod': kommun_kod, 'trakt': trakt,
                         'block': block, 'enhet': enhet}, timeout=180)
    r.raise_for_status()
    d = r.json()
    byggnader = [b for b in d.get('byggnader') or [] if b.get('on_property')]
    byggnader.sort(key=lambda b: -(b.get('area_kvm') or 0))
    if not byggnader:
        raise SystemExit('ingen on_property-byggnad for %s' % kommun_kod)
    b = byggnader[0]
    cs = b.get('coords_sweref', [])
    xs = [c[0] for c in cs]
    ys = [c[1] for c in cs]
    minx, miny, maxx, maxy = min(xs), min(ys), max(xs), max(ys)
    return {
        'center_lat': b['center'][0], 'center_lon': b['center'][1],
        'bw': maxx - minx, 'bh': maxy - miny,
        'area': b.get('area_kvm'),
    }


def _bygg_formdata(kommun_kod, trakt, block, enhet, byggnad, placement, inv):
    px, py = placement
    fd = {
        'kommun_kod': kommun_kod, 'kommun': 'placeholder',
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'in_detaljplan': 'true', 'eldstad_typ': 'braskamin',
        'antal_vaningar': '1', 'eldstad_vaning': 'bottenvaning',
        'rum_namn': 'Vardagsrum', 'rum_overvaning': '',
        'produkt_id': _CONTURA_I8,
        'tillverkare': 'Contura', 'modell': 'i8', 'typ': 'braskamin',
        'rokkanal_typ': 'invandig', 'atgard': 'installation',
        'byggnadstyp_etjanst': 'enbostadshus',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'montor_firma': 'Testfirma AB',
        'montor_namn': 'Test Kontakt',
        'montor_telefon': '070-000 00 00',
        'montor_epost': 'info@startklart.ai',
        'rokror_diameter_mm': '150',
        'innervagg_finns': inv.get('innervagg_finns', 'nej'),
        'innervagg_sidor': ','.join(inv.get('sidor') or []),
        'innervagg_brannbar': inv.get('brannbar', ''),
        'building_lat': '%.7f' % byggnad['center_lat'],
        'building_lon': '%.7f' % byggnad['center_lon'],
        'placement_x': '%.3f' % px,
        'placement_y': '%.3f' % py,
        'eld_riktning_grad': '270',
    }
    return fd


def _hamta_zip(sess, zip_rel):
    r = sess.get(_BAS + '/files/' + zip_rel, timeout=240)
    r.raise_for_status()
    return r.content


def _kor(sess, kommun_kod, trakt, block, enhet, placering, inv, utnamn):
    print('== %s %s %s:%s %s ==' % (
        kommun_kod, trakt, block, enhet, utnamn))
    byggnad = _hamta_byggnad(sess, kommun_kod, trakt, block, enhet)
    print('byggnad bw=%.1f bh=%.1f area=%.1f' % (
        byggnad['bw'], byggnad['bh'], byggnad['area']))
    if placering == 'vast':
        px, py = 1.5, byggnad['bh'] / 2.0
    elif placering == 'mitt':
        px, py = byggnad['bw'] / 2.0, byggnad['bh'] / 2.0
    else:
        raise SystemExit('okand placering: %s' % placering)
    fd = _bygg_formdata(kommun_kod, trakt, block, enhet, byggnad,
                        (px, py), inv)
    r = sess.post(_BAS + '/api/generate/eldstad', data=fd, timeout=300)
    print('status=%s' % r.status_code)
    if r.status_code != 200:
        print('body: ' + r.text[:800])
        raise SystemExit('fel')
    j = r.json()
    zip_rel = j.get('zip')
    zip_bytes_meta = j.get('zip_bytes') or 0
    print('zip=%s zip_bytes=%s' % (zip_rel, zip_bytes_meta))
    zb = _hamta_zip(sess, zip_rel)
    with open(os.path.join(_UT, utnamn + '.zip'), 'wb') as fh:
        fh.write(zb)
    zf = zipfile.ZipFile(io.BytesIO(zb))
    namn_pdf = None
    for n in zf.namelist():
        if 'Planritning' in n and n.endswith('.pdf'):
            namn_pdf = n
            break
    if namn_pdf is None:
        raise SystemExit('ingen Planritning i zip: ' + str(zf.namelist()))
    pdf_bytes = zf.read(namn_pdf)
    pdf_path = os.path.join(_UT, utnamn + '.pdf')
    with open(pdf_path, 'wb') as fh:
        fh.write(pdf_bytes)
    png_path = os.path.join(_UT, utnamn + '.png')
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    pix = doc[0].get_pixmap(dpi=200)
    pix.save(png_path)
    print('OK %s.pdf %s.png (%d bytes)' % (
        utnamn, utnamn, os.path.getsize(png_path)))
    return pdf_path, png_path


def _analyze_pdf(pdf_path):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    text = page.get_text()
    har_meter_skala = ('meter (skala' in text) or ('meter(skala' in text)
    har_innervagg_rad = 'Innerv\u00e4gg inom 1 m fr\u00e5n eldstaden' in text
    etikett_m = re.findall(r'\b\d+,\d\s*m\b', text)
    print('har_meter_skala=%s' % har_meter_skala)
    print('har_innervagg_rad=%s' % har_innervagg_rad)
    print('antal_N,N_m_etiketter=%d (prov: %s)' %
          (len(etikett_m), etikett_m[:10]))
    innervagg_rader = [ln for ln in text.splitlines()
                       if 'Innerv\u00e4gg inom 1' in ln]
    print('innervagg_text: %r' % (innervagg_rader[:3],))
    return {
        'text': text,
        'har_meter_skala': har_meter_skala,
        'har_innervagg_rad': har_innervagg_rad,
        'etikett_m': etikett_m,
    }


def _ingen_overlapp(pdf_path):
    doc = pymupdf.open(pdf_path)
    page = doc[0]
    textkod = page.get_text('rawdict')
    boxar = []
    for block in textkod.get('blocks', []):
        if block.get('type') != 0:
            continue
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                bbox = span.get('bbox')
                txt = span.get('text', '').strip()
                if not txt:
                    continue
                boxar.append((bbox, txt))
    def overlapp(a, b):
        ax0, ay0, ax1, ay1 = a
        bx0, by0, bx1, by1 = b
        return not (ax1 <= bx0 or bx1 <= ax0 or ay1 <= by0 or by1 <= ay0)
    namn_prefix = ['A', 'VARDAGSRUM', 'Innerv', '1 m', 'Byggnad',
                    'Pil', 'skala']
    konflikter = []
    for i in range(len(boxar)):
        for j in range(i + 1, len(boxar)):
            bba, ta = boxar[i]
            bbb, tb = boxar[j]
            if overlapp(bba, bbb):
                konflikter.append((ta, tb, bba, bbb))
    print('text-overlapp=%d (prov: %s)' % (
        len(konflikter), konflikter[:3]))
    return konflikter


if __name__ == '__main__':
    sess = _logga_in()
    inv_ja = {'innervagg_finns': 'ja',
              'sidor': ['framfor', 'vanster'], 'brannbar': 'ja'}
    pdf0160, png0160 = _kor(sess, '0160', 'LAH\u00c4LL', '12', '9',
                             'vast', inv_ja, 'plan_0160')
    r0160 = _analyze_pdf(pdf0160)
    k0160 = _ingen_overlapp(pdf0160)
    inv_nej = {'innervagg_finns': 'nej', 'sidor': [], 'brannbar': ''}
    pdf0188, png0188 = _kor(sess, '0188', 'MARUM', '8', '32',
                             'mitt', inv_nej, 'plan_0188')
    print('KLART')
