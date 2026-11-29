# -*- coding: utf-8 -*-
'''Rendera 510-fallen: Lahall + sex 501-fall + gavel A.'''
import io
import os
import sys
from shapely.geometry import Polygon as _Pg

sys.path.insert(0, '/Users/max/StartKlart')

from startklart.generators.fasadritning import rita_fasadritning
from startklart.routes.eldstad import (
    _bygg_fasad_dict, _klampa_placement_till_inre,
)

OUT = '/Users/max/StartKlart/output/korningar/510'

_LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]


def _lahall_d(rok='invandig', takform='sadeltak'):
    poly = _Pg([(c[0], c[1]) for c in _LAHALL_SW])
    px, py = 10.34, 1.71
    _nx, _ny, _ = _klampa_placement_till_inre(poly, px, py)
    return _bygg_fasad_dict(
        poly, _nx, _ny, 'T\u00e4by', 'LAH\u00c4LL 12:9',
        rok, takform, 2.7, 27.0, None, 1.0, None)


def _lahall_prod_d():
    '''Precis som produktionsfallet 508b: skorsten_over_nock_m=None sa NVI
    berakar och ger sk_topp under nock.'''
    poly = _Pg([(c[0], c[1]) for c in _LAHALL_SW])
    px, py = 10.34, 1.71
    _nx, _ny, _ = _klampa_placement_till_inre(poly, px, py)
    return _bygg_fasad_dict(
        poly, _nx, _ny, 'T\u00e4by', 'LAH\u00c4LL 12:9',
        'invandig', 'sadeltak', 2.7, 27.0, None, None, None)


def _simple_d(langd, bredd, takform, rok='invandig', vagg=2.7, lut=27.0):
    poly = _Pg([(0, 0), (langd, 0), (langd, bredd), (0, bredd)])
    px, py = langd / 2.0, bredd / 2.0
    return _bygg_fasad_dict(
        poly, px, py, 'Prov', 'Prov 1:1',
        rok, takform, vagg, lut, None, 1.0, None)


def _utan_d():
    poly = _Pg([(0, 0), (12, 0), (12, 8), (0, 8)])
    px, py = 11.95, 4.0
    return _bygg_fasad_dict(
        poly, px, py, 'Prov', 'Prov 1:1',
        'utanpaliggande', 'sadeltak', 2.7, 27.0, None, 1.0, None)


def _utanpa_a_d():
    poly = _Pg([(0, 0), (12, 0), (12, 8), (0, 8)])
    px, py = 0.05, 4.0
    return _bygg_fasad_dict(
        poly, px, py, 'Prov', 'Prov 1:1',
        'utanpaliggande', 'sadeltak', 2.7, 27.0, None, 1.0, None)


def _rend(namn, d, med_forhandsvisning=False):
    pdf, png, meta = rita_fasadritning(d)
    with open(os.path.join(OUT, namn + '.pdf'), 'wb') as f:
        f.write(pdf)
    with open(os.path.join(OUT, namn + '.png'), 'wb') as f:
        f.write(png)
    import pymupdf
    doc = pymupdf.open(stream=pdf, filetype='pdf')
    for i, page in enumerate(doc):
        pm = page.get_pixmap(dpi=140)
        pm.save(os.path.join(OUT, namn + '_blad%d.png' % (i + 1)))
    doc.close()
    if med_forhandsvisning:
        d2 = dict(d)
        d2['_forhandsvisning'] = True
        _, png_fv, _ = rita_fasadritning(d2)
        with open(os.path.join(OUT, namn + '_forhandsvisning.png'), 'wb') as f:
            f.write(png_fv)
    print(namn, 'skala_blad_1=', meta['skala_blad_1'],
          'skala_blad_2=', meta['skala_blad_2'])


def main():
    _rend('1_lahall_sadeltak', _lahall_d(), med_forhandsvisning=True)
    _rend('2_pulpettak_12x8', _simple_d(12, 8, 'pulpettak', lut=15.0))
    _rend('3_valmat_15x10', _simple_d(15, 10, 'valmat'))
    _rend('4_platt_15x10', _simple_d(15, 10, 'platt', lut=0.0))
    _rend('5_utanpaliggande_gavel', _utan_d())
    _rend('6_stor_20x9', _simple_d(20, 9, 'sadeltak', vagg=2.75, lut=27.0))
    _rend('7_utanpa_gavel_a', _utanpa_a_d())
    _rend('8_lahall_prod_508b', _lahall_prod_d(), med_forhandsvisning=True)


if __name__ == '__main__':
    main()
