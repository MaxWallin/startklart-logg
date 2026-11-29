#!/usr/bin/env python3
'''Kontroll av e2e-utdata: fasadritning i zip, sidor i kundguide.'''
import os
import sys
import zipfile

import fitz

KOMMUNER = ['0115', '0117', '0160', '0162', '0188']
UT = os.path.dirname(os.path.abspath(__file__))


def sidor(pdf):
    doc = fitz.open(pdf)
    n = doc.page_count
    doc.close()
    return n


def inspektera(k):
    base = os.path.join(UT, k)
    zpath = os.path.join(base, 'paket.zip')
    gpath = os.path.join(base, 'kundguide.pdf')
    if not os.path.exists(base):
        print('%s: saknas (e2e timeoutade)' % k)
        return
    if not os.path.exists(zpath):
        print('%s: paket.zip saknas' % k)
        return
    with zipfile.ZipFile(zpath) as zf:
        namn = zf.namelist()
    fasad = [m for m in namn if 'Fasadritning' in m or 'Fasad' in m]
    gs = sidor(gpath) if os.path.exists(gpath) else -1
    print('%s: zip-medlemmar=%s fasad=%s kundguide_sidor=%d' %
          (k, len(namn), fasad, gs))


def main():
    for k in KOMMUNER:
        inspektera(k)


if __name__ == '__main__':
    main()
