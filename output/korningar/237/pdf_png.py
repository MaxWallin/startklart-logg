# -*- coding: utf-8 -*-
'''Session 237: generera Materialinventering-PDF via endpoint, ladda ner
rivning-zippen, lista medlemmarna och exportera sida 1 av PDF:en som PNG.
'''
import json
import os
import sys
import urllib.request
import zipfile

OUT = os.path.dirname(__file__)
URL = 'http://localhost:8000'


def _post(path, body):
    req = urllib.request.Request(URL + path,
                                 data=json.dumps(body).encode('utf-8'),
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, json.loads(r.read().decode('utf-8'))


def main():
    sid = 's237mi'
    inv = {k: {'svar': 'Nej'} for k in [
        'pcb', 'kvicksilver', 'koldmedier', 'impregnerat_tra',
        'tjarpapp', 'elektronik', 'oljetank', 'ovrigt']}
    inv['asbest'] = {'svar': 'Ja',
                     'plats': 'Eternitplattor p\u00e5 fasad',
                     'hantering': 'L\u00e4mnas till godk\u00e4nd mottagare'}
    inv['bly'] = {'svar': 'Vet ej'}

    status, data = _post('/api/generate/materialinventering', {
        'trakt': 'MENJA', 'block': '6', 'enhet': '',
        'kommun_kod': '0162', 'byggnadstyp': 'Komplementbyggnad',
        'area_kvm': 45, 'session_id': sid,
        'inventering': inv, 'aterbruk': 'Takpannor s\u00e4ljs',
    })
    print('POST status:', status, 'file:', data.get('file'))

    _, kr = _post('/api/generate/kontrollplan_rivning', {
        'trakt': 'MENJA', 'block': '6', 'enhet': '',
        'kommun_kod': '0162', 'byggnadstyp': 'Komplementbyggnad',
        'area_kvm': 45, 'session_id': sid})
    _, rp = _post('/api/generate/rivningsplan', {
        'trakt': 'MENJA', 'block': '6', 'enhet': '',
        'kommun_kod': '0162', 'byggnadstyp': 'Komplementbyggnad',
        'area_kvm': 45, 'session_id': sid})

    status, zip_resp = _post('/api/generate/rivning_zip', {
        'trakt': 'MENJA', 'block': '6', 'enhet': '', 'session_id': sid})
    print('ZIP status:', status, 'zip:', zip_resp.get('zip'),
          'count:', zip_resp.get('zip_count'))
    print('files:')
    for f in zip_resp.get('files', []):
        print(' -', f)

    pdf_rel = data.get('file')
    pdf_abs = os.path.join('output', pdf_rel)
    import fitz
    doc = fitz.open(pdf_abs)
    page = doc.load_page(0)
    pix = page.get_pixmap(dpi=140)
    png = os.path.join(OUT, 'materialinventering_sida1.png')
    pix.save(png)
    doc.close()
    print('PNG:', png, os.path.getsize(png), 'bytes')


if __name__ == '__main__':
    main()
