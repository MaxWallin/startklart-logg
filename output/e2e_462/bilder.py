# -*- coding: utf-8 -*-
'''Session 462: kontrollplan_rivning_sida1.png (120 dpi via riktiga
/api/generate/kontrollplan_rivning med trakt=LAH\u00c4LL 12:9).'''
import json
import os
import urllib.request

import pymupdf


_UT = os.path.dirname(os.path.abspath(__file__))
_BASE = os.environ.get('STARTKLART_URL', 'http://127.0.0.1:8000')


def _kontrollplan_png():
    body = json.dumps({
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'kommun_kod': '0160',
        'byggnadstyp': 'Garage',
        'area_kvm': 30.0,
    }).encode('utf-8')
    req = urllib.request.Request(
        _BASE + '/api/generate/kontrollplan_rivning',
        data=body,
        headers={'Content-Type': 'application/json'},
        method='POST')
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode('utf-8'))
    rel = data['file']
    repo = os.path.dirname(os.path.dirname(_UT))
    pdf_path = os.path.join(repo, 'startklart', 'output', rel)
    pdf_path = os.path.abspath(pdf_path)
    print('PDF:', pdf_path)
    doc = pymupdf.open(pdf_path)
    p0 = doc[0]
    m = pymupdf.Matrix(120 / 72.0, 120 / 72.0)
    pix = p0.get_pixmap(matrix=m)
    out = os.path.join(_UT, 'kontrollplan_rivning_sida1.png')
    pix.save(out)
    doc.close()
    print('OK:', out)


if __name__ == '__main__':
    _kontrollplan_png()
