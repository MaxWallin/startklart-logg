'''AOA-diagnostik 566c: lodratta matt per fall/blad fore och efter.'''
import os
import sys

sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..', '..', '..')))

import pymupdf

from tests.test_fasadritning_tva_blad_501 import (
    _rendera_alla_fall, _lodratta_dim, _plan_nyckel_zon_pt as _ny_zon,
)


def _gammal_zon(page):
    zoner = []
    for block in page.get_text('dict').get('blocks', []):
        for line in block.get('lines', []):
            for span in line.get('spans', []):
                txt = span.get('text', '').strip()
                bb = span.get('bbox')
                if not bb:
                    continue
                if txt.startswith('Planskiss 1:') or 'Nyckelplan' in txt:
                    zoner.append((bb[0] - 350, bb[1] - 200,
                                  bb[2] + 30, bb[3] + 200))
    return zoner


def _rakna(dims, zoner):
    return [d for d in dims
            if not any(ez[0] <= d[0] <= ez[2] for ez in zoner)]


def main():
    _, cases = _rendera_alla_fall()
    namn_att_visa = ('valmat_15x10', 'lahall_sadeltak')
    for case_namn, pdf in cases:
        if case_namn not in namn_att_visa:
            continue
        doc = pymupdf.open(stream=pdf, filetype='pdf')
        for page_idx in (0, 1):
            page = doc[page_idx]
            dims = _lodratta_dim(page)
            fore = _rakna(dims, _gammal_zon(page))
            efter = _rakna(dims, _ny_zon(page))
            fore_x = sorted(round(d[0], 1) for d in fore)
            efter_x = sorted(round(d[0], 1) for d in efter)
            diff = sorted(set(fore_x) - set(efter_x))
            print('%s blad %d: fore=%d efter=%d'
                  % (case_namn, page_idx + 1, len(fore), len(efter)))
            print('  fore_x_pt  = %s' % fore_x)
            print('  efter_x_pt = %s' % efter_x)
            print('  forsvunna_x_pt = %s' % diff)
        doc.close()


if __name__ == '__main__':
    main()
