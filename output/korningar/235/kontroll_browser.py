# -*- coding: utf-8 -*-
'''Session 235: kontroll av rivningsflodet via HTTP (anmalan + lov).

For 0117 OSTERAKER MARGRETELUND 13:4 (lov, inom detaljplan): skapar
3_Rivningsplan.pdf + 2_Kontrollplan_rivning.pdf + Materialinventering.pdf
via API; situationsplanen laggs manuellt som dummy-PNG eftersom API-anropet
mot Lantmateriet kraver berakning av ortofoto.
For 0162 DANDERYD MENJA 6 (anmalan): bara kontrollplan + rivningsplan + mi.

Lastar ner zip, listar medlemmar, renderar sida 1 av materialinventering
som PNG via PyMuPDF.
'''
import os
import json
import struct
import time
import urllib.request
import zipfile

BAS = 'http://127.0.0.1:8000'
UT = os.path.dirname(os.path.abspath(__file__))


def _post(path, data):
    body = json.dumps(data).encode()
    req = urllib.request.Request(BAS + path, data=body,
        headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, json.loads(r.read().decode())


def _get(path):
    with urllib.request.urlopen(BAS + path, timeout=30) as r:
        return r.read()


def _dummy_png(path):
    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = struct.pack('>IIBBBBB', 1, 1, 8, 2, 0, 0, 0)
    def _chunk(typ, data):
        import zlib
        return (struct.pack('>I', len(data)) + typ + data
                + struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff))
    idat_raw = b'\x00\xff\xff\xff'
    import zlib
    idat = zlib.compress(idat_raw)
    with open(path, 'wb') as f:
        f.write(sig)
        f.write(_chunk(b'IHDR', ihdr))
        f.write(_chunk(b'IDAT', idat))
        f.write(_chunk(b'IEND', b''))


def _slug(trakt, block, enhet, sid):
    s = ('rivning_' + trakt.lower().replace(' ', '_')
         + '_' + str(block) + '_' + str(enhet) + '_' + sid)
    return s


def _kor_scenario(trakt, block, enhet, kommun_kod, byggnadstyp, lov):
    sid = ('s235' + kommun_kod).ljust(8, 'x')[:8]
    _post('/api/generate/kontrollplan_rivning', {
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'byggnadstyp': byggnadstyp, 'area_kvm': 30, 'session_id': sid})
    _post('/api/generate/rivningsplan', {
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'byggnadstyp': byggnadstyp, 'area_kvm': 30, 'session_id': sid})
    _post('/api/generate/materialinventering', {
        'trakt': trakt, 'block': block, 'enhet': enhet,
        'kommun_kod': kommun_kod, 'byggnadstyp': byggnadstyp,
        'area_kvm': 30, 'session_id': sid})
    if lov:
        proj = os.path.join('output', _slug(trakt, block, enhet, sid))
        _dummy_png(os.path.join(proj, 'situationsplan.png'))
    code, data = _post('/api/generate/rivning_zip', {
        'trakt': trakt, 'block': block, 'enhet': enhet, 'session_id': sid})
    return sid, data


def _rendera_sida_1(pdf_path, png_path):
    import fitz
    doc = fitz.open(pdf_path)
    page = doc[0]
    pix = page.get_pixmap(dpi=120)
    pix.save(png_path)
    doc.close()
    return os.path.getsize(png_path)


def main():
    print('==== LOV 0117 MARGRETELUND 13:4 ====')
    sid_lov, lov = _kor_scenario('MARGRETELUND', '13', '4', '0117',
                                  'Garage', lov=True)
    print(json.dumps(lov, indent=2, ensure_ascii=False))
    print('==== ANMALAN 0162 MENJA 6 ====')
    sid_anm, anm = _kor_scenario('MENJA', '6', '', '0162',
                                  'Komplementbyggnad', lov=False)
    print(json.dumps(anm, indent=2, ensure_ascii=False))
    pdf = os.path.join('output', _slug('MENJA', '6', '', sid_anm),
                       'materialinventering.pdf')
    png = os.path.join(UT, 'materialinventering_sida1.png')
    nb = _rendera_sida_1(pdf, png)
    print('PNG storlek bytes:', nb)


if __name__ == '__main__':
    main()
