# -*- coding: utf-8 -*-
'''Renderar fasadritning_fore.png som visar hoptryckningen fore rattningen.

Vi apar den gamla xlim-logiken genom att satta xlim igen efter
rita_fasadritning. Enklast: kalla generatorn i monkey-patchat lage.
'''
import os
import sys

sys.path.insert(0, os.path.abspath('.'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pymupdf

from startklart.generators import fasadritning as _fa

_ORIG_LANG = _fa._rita_vy_langsida
_ORIG_GAV = _fa._rita_vy_gavel


def _fore_langsida(ax, d, nock, y_min, y_max, vaderstreck, med_planskiss,
                    flip=False):
    res = _ORIG_LANG(ax, d, nock, y_min, y_max, vaderstreck, med_planskiss,
                     flip=flip)
    langd = float(d['langd_m'])
    ax.set_xlim(-3.5, langd + 3.5)
    return res


def _fore_gavel(ax, d, nock, y_min, y_max, vaderstreck, med_planskiss,
                 flip=False):
    res = _ORIG_GAV(ax, d, nock, y_min, y_max, vaderstreck, med_planskiss,
                     flip=flip)
    bredd = float(d['bredd_m'])
    ax.set_xlim(-3.5, bredd + 3.5)
    return res


_fa._rita_vy_langsida = _fore_langsida
_fa._rita_vy_gavel = _fore_gavel


poly = [(0, 0), (12.4, 0), (12.4, 8.7), (0, 8.7)]
d = dict(kommunnamn='T\u00e4by', beteckning='T\u00e4by LAH\u00c4LL 12:9',
         langd_m=12.4, bredd_m=8.7, takform='sadeltak',
         vagghojd_m=2.75, nockhojd_m=4.92,
         skorsten_over_nock_m=1.0,
         skorsten_x_m=6.2, skorsten_y_m=4.35,
         polygon=poly, skorsten_punkt=(6.2, 4.35))

pdf, _, meta = _fa.rita_fasadritning(d)
doc = pymupdf.open(stream=pdf, filetype='pdf')
pix = doc[0].get_pixmap(dpi=150)
pix.save('output/e2e_409/fasadritning_fore.png')
doc.close()
print('fore', meta['sidformat'], meta['langsida_mm'])
