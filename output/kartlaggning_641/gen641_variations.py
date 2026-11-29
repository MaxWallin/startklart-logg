'''641: prova flera placeringar och takformer for att hitta Max fall.'''
import os
import sys
sys.path.insert(0, '/Users/max/StartKlart')

from shapely.geometry import Polygon
from startklart.generators.fasad_geometri import byggnad_matt, skorsten_lage
from startklart.generators.fasadritning import rita_fasadritning
import pymupdf as fitz

UT = '/Users/max/StartKlart/output/kartlaggning_641/variations'
os.makedirs(UT, exist_ok=True)

LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]
poly = Polygon([(float(c[0]), float(c[1])) for c in LAHALL_SW])
langd, bredd, _ = byggnad_matt(poly)
print('langd=%.2f bredd=%.2f' % (langd, bredd))

fall = [
    ('a_hog_px_py', 10.34, 1.71, 'sadeltak', 2.75, 4.92),
    ('b_lag_px_py', 2.0, 2.0, 'sadeltak', 2.75, 4.92),
    ('c_mitten', 6.5, 4.0, 'sadeltak', 2.75, 4.92),
    ('d_vid_hornet', 5.0, 7.5, 'sadeltak', 2.75, 4.92),
    ('e_platt_tak', 6.5, 4.0, 'platt', 2.75, 2.75),
    ('f_pulpettak', 6.5, 4.0, 'pulpettak', 2.75, 4.92),
    ('g_valmat', 6.5, 4.0, 'valmat', 2.75, 4.92),
    ('h_mansard', 6.5, 4.0, 'mansard', 2.75, 4.92),
    ('i_lag_vagg', 6.5, 4.0, 'sadeltak', 2.3, 3.4),
    ('j_hog_vagg_nock_lag', 6.5, 4.0, 'sadeltak', 2.7, 2.9),
]

for namn, px, py, tf, vh, nh in fall:
    tpx = poly.bounds[0] + px
    tpy = poly.bounds[1] + py
    sxm, sym = skorsten_lage(poly, (tpx, tpy))
    sxm = max(0.0, min(langd, sxm))
    sym = max(0.0, min(bredd, sym))
    d = {
        'kommunnamn': 'Taby kommun', 'beteckning': 'Lahall 12:9',
        'langd_m': langd, 'bredd_m': bredd, 'takform': tf,
        'vagghojd_m': vh, 'nockhojd_m': nh,
        'skorsten_x_m': sxm, 'skorsten_y_m': sym,
        'polygon': list(poly.exterior.coords)[:-1],
        'skorsten_punkt': (tpx, tpy),
        'rokkanal_typ': 'invandig',
        '_utanpa_nearest': None, '_forhandsvisning': True,
    }
    try:
        pdf, png, meta = rita_fasadritning(d)
    except Exception as e:
        print(namn, 'FAIL', repr(e))
        continue
    with open(os.path.join(UT, namn + '_forhandsvisning.png'), 'wb') as f:
        f.write(png)
    d2 = dict(d); d2.pop('_forhandsvisning', None)
    try:
        pdf2, _, _ = rita_fasadritning(d2)
        doc = fitz.open(stream=pdf2, filetype='pdf')
        txt_bl2 = doc[1].get_text('text') if doc.page_count > 1 else ''
        flag = {
            'rokk': 'schematisk' in txt_bl2 or 'dold' in txt_bl2,
            'eld': 'Eldstad' in txt_bl2,
        }
        doc.close()
    except Exception as e:
        flag = 'ERR ' + repr(e)
    print(namn, 'sxm=%.2f sym=%.2f' % (sxm, sym), flag)
