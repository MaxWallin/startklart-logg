'''WQ-3 (c) del 2: rivningens kontrollplan 0160 LAHALL 12:9.

Krav:
- Ingen 'Vedspisar' i texten.
- Underrubrik 'Enligt PBL 10 kap. 6-8 §§' i samma x som rubriken (tolerans 0,5 pt).
Rendera till PNG 120 dpi.
'''
import io
import json
import os
import sys
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


def _login():
    kod = open('lokal_hemligt/pilotkod_e2e.txt').read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _post_json(url, body, cookie):
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(
        url, data=data,
        headers={'Content-Type': 'application/json'})
    req.add_header('Cookie', cookie)
    r = urllib.request.urlopen(req, timeout=60)
    return r.status, r.read()


def _get(url, cookie):
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    r = urllib.request.urlopen(req, timeout=60)
    return r.status, r.read()


def main():
    cookie = _login()
    print('login ok')
    body = {
        'trakt': 'LAHALL', 'block': '12', 'enhet': '9',
        'kommun_kod': '0160',
        'byggnadstyp': 'Komplementbyggnad',
        'area_kvm': 40.0,
    }
    code, resp = _post_json(BAS + '/api/generate/kontrollplan_rivning', body, cookie)
    print('kontrollplan_rivning HTTP=%d %s' % (code, resp[:200]))
    assert code == 200, 'forvantat 200, fick %d' % code
    j = json.loads(resp)
    file_rel = j['file']
    # Hamta filen
    code2, pdf = _get(BAS + '/files/' + file_rel, cookie)
    print('fil HTTP=%d bytes=%d' % (code2, len(pdf)))
    assert code2 == 200
    out_pdf = os.path.join(HAR, '0160', 'rivning_kontrollplan.pdf')
    with open(out_pdf, 'wb') as f:
        f.write(pdf)
    # Text-extrahera
    import pymupdf
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    txt = '\n'.join(p.get_text() for p in doc)
    # Underrubrik + rubrik positioner: anvand page.get_text('dict') for koord
    sida = doc[0]
    dct = sida.get_text('dict')
    rubrik_x = None
    underrubr_x = None
    for blk in dct['blocks']:
        if 'lines' not in blk:
            continue
        for ln in blk['lines']:
            for sp in ln['spans']:
                t = sp['text'].strip()
                x = sp['bbox'][0]
                if t.startswith('Kontrollplan') and rubrik_x is None:
                    rubrik_x = x
                    print('rubrik "%s" x=%.3f pt' % (t, x))
                if '10 kap' in t and underrubr_x is None:
                    underrubr_x = x
                    print('underrubrik "%s" x=%.3f pt' % (t, x))
    doc.close()
    # Rendera till PNG
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    for i, p in enumerate(doc):
        pix = p.get_pixmap(dpi=120)
        pix.save(os.path.join(HAR, '0160',
                               'rivning_kontrollplan_sid%d.png' % (i + 1)))
    doc.close()
    with open(os.path.join(HAR, '0160', 'rivning_kontrollplan_text.txt'),
              'w', encoding='utf-8') as f:
        f.write(txt)
    print('TEXT forsta 400:', repr(txt[:400]))
    assert 'Vedspisar' not in txt, "Vedspisar fanns i rivning kontrollplan"
    assert rubrik_x is not None and underrubr_x is not None, \
        'rubrik/underrubrik hittades inte'
    diff = abs(rubrik_x - underrubr_x)
    print('rubrik_x=%.3f underrubr_x=%.3f diff=%.3f pt' % (
        rubrik_x, underrubr_x, diff))
    assert diff <= 0.5, 'rubrik/underrubrik x-diff %.3f > 0.5 pt' % diff
    print('=== (c) rivning kontrollplan OK ===')


if __name__ == '__main__':
    main()
