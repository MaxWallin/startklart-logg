'''641: generera fasadritning for LAHALL 12:9, ny invandig skorsten, utan genomforing.

Importerar bara generators/ (ingen config).
Kallas som: python3 gen641.py <repo_root> <ut_dir>
'''
import io
import json
import os
import sys

REPO = sys.argv[1]
UT = sys.argv[2]
sys.path.insert(0, REPO)
os.makedirs(UT, exist_ok=True)

from shapely.geometry import Polygon
from startklart.generators.fasad_geometri import (
    byggnad_matt, skorsten_lage,
)
from startklart.generators.fasadritning import rita_fasadritning

LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]
poly = Polygon([(float(c[0]), float(c[1])) for c in LAHALL_SW])

langd, bredd, _vink = byggnad_matt(poly)
px_lok = 10.34
py_lok = 1.71
tpx = poly.bounds[0] + px_lok
tpy = poly.bounds[1] + py_lok
sxm, sym = skorsten_lage(poly, (tpx, tpy))
sxm = max(0.0, min(langd, sxm))
sym = max(0.0, min(bredd, sym))

d = {
    'kommunnamn': 'Taby kommun', 'beteckning': 'Lahall 12:9',
    'langd_m': langd, 'bredd_m': bredd, 'takform': 'sadeltak',
    'vagghojd_m': 2.75,
    'nockhojd_m': 4.92,
    'skorsten_x_m': sxm, 'skorsten_y_m': sym,
    'polygon': list(poly.exterior.coords)[:-1],
    'skorsten_punkt': (tpx, tpy),
    'rokkanal_typ': 'invandig',
    '_utanpa_nearest': None,
}

d_fv = dict(d); d_fv['_forhandsvisning'] = True
pdf_fv, png_fv, meta_fv = rita_fasadritning(d_fv)
with open(os.path.join(UT, 'forhandsvisning.png'), 'wb') as f:
    f.write(png_fv)

pdf_prod, png_prod, meta_prod = rita_fasadritning(dict(d))
with open(os.path.join(UT, 'production.pdf'), 'wb') as f:
    f.write(pdf_prod)

import pymupdf as fitz
doc = fitz.open(stream=pdf_prod, filetype='pdf')
for i in range(doc.page_count):
    page = doc[i]
    pix = page.get_pixmap(dpi=120)
    pix.save(os.path.join(UT, 'production_sida%d.png' % (i + 1)))
    txt = page.get_text('text')
    with open(os.path.join(UT, 'production_sida%d.txt' % (i + 1)), 'w') as f:
        f.write(txt)
doc.close()

sida2 = open(os.path.join(UT, 'production_sida2.txt')).read()
flagg = {
    'rokkanal_label': 'invandig, schematisk' in sida2 or 'invandig, dold' in sida2 or 'inv\u00e4ndig, schematisk' in sida2 or 'inv\u00e4ndig, dold' in sida2,
    'eldstad_label': 'Eldstad' in sida2,
    'a_matt': 'A-m\u00e5tt' in sida2 or 'A-matt' in sida2,
}

with open(os.path.join(UT, 'meta.json'), 'w') as f:
    json.dump({
        'langd_m': langd, 'bredd_m': bredd,
        'skorsten_x_m': sxm, 'skorsten_y_m': sym,
        'rokkanal_typ': d.get('rokkanal_typ'),
        '_a_matt_m': d.get('_a_matt_m'),
        'flaggor_sida2': flagg,
    }, f, indent=2, ensure_ascii=False)

print('OK', UT, 'flaggor:', flagg)
