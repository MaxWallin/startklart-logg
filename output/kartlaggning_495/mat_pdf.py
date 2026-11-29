#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Mater cc-avstand ur produktionens 3_Fasadritning.pdf (zip ur 494).
Skalan ar 1:100 => 1 mm pa pappret = 10 mm = 0,01 m i verkligheten.

Gor det genom att leta pa text 'Avst\u00e5nd cc skorsten\u2013nock' och
skriva ut raden; inga pixlar behovs — texten vi ser i PDF:en ar
sanningen for det genererade meta-objektet.
'''
import os
import re
import subprocess
import sys
import zipfile

ZIP = '/Users/max/StartKlart/output/e2e_prod_494/paket.zip'
UT = os.path.dirname(os.path.abspath(__file__))


def extrahera():
    out = os.path.join(UT, '_pdf')
    os.makedirs(out, exist_ok=True)
    with zipfile.ZipFile(ZIP) as z:
        namn = None
        for n in z.namelist():
            if 'asad' in n.lower() and n.endswith('.pdf'):
                namn = n
                break
        if not namn:
            print('ingen fasad-pdf hittades i zip:'); print(z.namelist())
            sys.exit(1)
        dst = os.path.join(out, 'fasad.pdf')
        with z.open(namn) as src, open(dst, 'wb') as dh:
            dh.write(src.read())
        print('extraherade: %s -> %s' % (namn, dst))
        return dst


def las_text(pdf):
    try:
        import pypdf  # noqa
    except Exception:
        try:
            from PyPDF2 import PdfReader  # type: ignore
        except Exception:
            print('pypdf/PyPDF2 saknas; forsok med fitz')
            raise
        r = PdfReader(pdf)
        return '\n'.join(p.extract_text() or '' for p in r.pages)
    from pypdf import PdfReader
    r = PdfReader(pdf)
    return '\n'.join(p.extract_text() or '' for p in r.pages)


def main():
    pdf = extrahera()
    txt = las_text(pdf)
    print('---- rader med cc eller skorsten ----')
    for rad in txt.split('\n'):
        if ('cc' in rad.lower() or 'nock' in rad.lower()
                or 'skorsten' in rad.lower() or 'avst' in rad.lower()):
            print('  ' + rad.strip())
    print('---- END ----')

    # Hitta siffra efter cc skorsten-nock
    m = re.search(
        r'Avst.{0,3}nd cc skorsten.{0,3}nock\s+([0-9]+[,.][0-9]+)\s*m', txt)
    if m:
        print('PDF-text: cc=%s m' % m.group(1))


if __name__ == '__main__':
    main()
