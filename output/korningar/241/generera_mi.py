'''Session 241: generera Materialinventering lokalt for 0117 MARGRETELUND 13:4.'''
import os
import sys

_DIR = os.path.dirname(os.path.abspath(__file__))
_ROT = os.path.abspath(os.path.join(_DIR, '..', '..', '..'))
sys.path.insert(0, _ROT)

import pymupdf

from startklart.config import KOMMUNNAMN
from startklart.generators import generate_materialinventering

_FI = {'trakt': 'MARGRETELUND', 'block': '13', 'enhet': '4'}
_BY = {'typ': 'Komplementbyggnad', 'area_kvm': 30, 'andamal': 'Garage'}
_INV = {
    'asbest': {'svar': 'Ja', 'plats': 'Eternitplattor pa fasad',
               'hantering': 'L\u00e4mnas till godk\u00e4nd mottagare'},
    'pcb': {'svar': 'Nej'},
    'bly': {'svar': 'Vet ej'},
    'kvicksilver': {'svar': 'Nej'},
    'koldmedier': {'svar': 'Nej'},
    'impregnerat_tra': {'svar': 'Nej'},
    'tjarpapp': {'svar': 'Nej'},
    'elektronik': {'svar': 'Nej'},
    'oljetank': {'svar': 'Nej'},
    'ovrigt': {'svar': 'Nej'},
}


def main():
    kn = KOMMUNNAMN['0117']
    pdf = os.path.join(_DIR, 'materialinventering_0117.pdf')
    generate_materialinventering(_FI, _BY, kn, pdf,
                                 inventering=_INV, aterbruk='Takpannor s\u00e4ljs')
    sz = os.path.getsize(pdf)
    print('PDF %s %d bytes' % (pdf, sz))
    doc = pymupdf.open(pdf)
    sida1 = doc[0]
    pix = sida1.get_pixmap(dpi=150)
    png = os.path.join(_DIR, 'materialinventering_0117_sida1.png')
    pix.save(png)
    doc.close()
    print('PNG %s %d bytes' % (png, os.path.getsize(png)))


if __name__ == '__main__':
    sys.exit(main() or 0)
