# -*- coding: utf-8 -*-
'''Session 239: generera Materialinventering + hela rivningspaketet,
spara sida 1 som PNG och lista zip-innehall.'''
import json
import os

import urllib.request

URL = 'http://localhost:8000'
OUT = os.path.dirname(__file__)


def _post(path, body):
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(URL + path, data=data,
        headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, json.loads(r.read())


def main():
    sid = 's239mi'
    inv = {k: {'svar': 'Nej'} for k in [
        'pcb', 'kvicksilver', 'koldmedier', 'impregnerat_tra',
        'tjarpapp', 'elektronik', 'oljetank', 'ovrigt']}
    inv['asbest'] = {'svar': 'Ja', 'plats': 'Eternitplattor p\u00e5 fasad',
                     'hantering': 'L\u00e4mnas till godk\u00e4nd mottagare'}
    inv['bly'] = {'svar': 'Vet ej'}
    body = {
        'trakt': 'MENJA', 'block': '6', 'enhet': '',
        'kommun_kod': '0162', 'session_id': sid,
        'byggnadstyp': 'Komplementbyggnad', 'area_kvm': 45,
        'inventering': inv, 'aterbruk': 'Takpannor s\u00e4ljs',
    }
    s1, d1 = _post('/api/generate/materialinventering', body)
    print('POST status:', s1, 'file:', d1.get('file'))
    _post('/api/generate/rivningsplan', body)
    _post('/api/generate/kontrollplan_rivning', body)
    s2, d2 = _post('/api/generate/rivning_zip',
        {'trakt': 'MENJA', 'block': '6', 'enhet': '', 'session_id': sid})
    print('ZIP status:', s2, 'zip:', d2.get('zip'), 'count:', d2.get('zip_count'))
    print('files:')
    for f in d2.get('files', []):
        print(' -', f)
    pdf_rel = d1['file']
    pdf_abs = os.path.join(os.getcwd(), 'output', pdf_rel)
    import pymupdf
    doc = pymupdf.open(pdf_abs)
    pix = doc[0].get_pixmap(dpi=140)
    png = os.path.join(OUT, 'materialinventering_sida1.png')
    pix.save(png)
    doc.close()
    print('PNG:', png, os.path.getsize(png), 'bytes')


if __name__ == '__main__':
    main()
