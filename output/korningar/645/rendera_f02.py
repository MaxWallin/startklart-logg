'''Rendera F-02 (sida 2) for befintlig och ny invandig under nock, LAHALL 12:9.'''
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..', '..'))

import pymupdf

from startklart.generators.fasadritning import rita_fasadritning
from startklart import regelregister


def _bas(**kw):
    bas = dict(kommunnamn='T\u00e4by',
               beteckning='T\u00e4by Lah\u00e4ll 12:9',
               langd_m=12.4, bredd_m=8.7, takform='sadeltak',
               vagghojd_m=2.75, nockhojd_m=4.92,
               skorsten_x_m=6.2, skorsten_y_m=1.0)
    bas.update(kw)
    return bas


def _rendera(d, namn):
    pdf, _, _ = rita_fasadritning(d)
    pdf_sokv = os.path.join(HAR, namn + '.pdf')
    with open(pdf_sokv, 'wb') as f:
        f.write(pdf)
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    pix = doc[1].get_pixmap(dpi=140)
    png_sokv = os.path.join(HAR, namn + '_sida2.png')
    pix.save(png_sokv)
    text = doc[1].get_text()
    doc.close()
    print('skrev', png_sokv)
    for frag in ('Not 1', 'se not 1', 'Befintlig skorsten', 'Skorstenen under nock'):
        print('  %-28s %s' % (frag + ':', frag in text))


def main():
    _orig = regelregister.las

    def _fake(regel_id):
        regel = _orig(regel_id)
        if regel_id == 'skorsten_genomforing':
            regel = dict(regel)
            regel['status'] = 'facit'
        return regel

    regelregister.las = _fake

    print('=== F-02 befintlig under nock ===')
    _rendera(_bas(rokkanal_typ='befintlig',
                   befintlig_skorsten_hojd_over_tak_m=1.0),
              'F02_befintlig_under_nock')
    print('\n=== F-02 ny invandig under nock ===')
    _rendera(_bas(rokkanal_typ='invandig'),
              'F02_ny_invandig_under_nock')


if __name__ == '__main__':
    main()
