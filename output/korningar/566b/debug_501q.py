'''Debug 501q — rendera valmat_15x10 blad 1 och lista linjer runt 1079.3,602.0 pt.'''
import io
import pymupdf
from shapely.geometry import Polygon as _Pg
from startklart.generators.fasadritning import rita_fasadritning
from startklart.routes.eldstad import _bygg_fasad_dict


def _simple_d(langd, bredd, takform, rok='invandig', vagg=2.7, lut=27.0):
    poly = _Pg([(0, 0), (langd, 0), (langd, bredd), (0, bredd)])
    px, py = langd / 2.0, bredd / 2.0
    return _bygg_fasad_dict(
        poly, px, py, 'Prov', 'Prov 1:1',
        rok, takform, vagg, lut, None, None, None)


pdf, _, _ = rita_fasadritning(_simple_d(15, 10, 'valmat'))
doc = pymupdf.open(stream=pdf, filetype='pdf')
page = doc[0]
pt_per_mm = 72.0 / 25.4

TARGET_X = 1079.3
TARGET_Y = 602.0

print('=== lodratta mattlinjer (width=0.18mm, ej dashed), x nara 1079.3 ===')
matt_pt = 0.18 / 25.4 * 72.0
for d_ in page.get_drawings():
    w = d_.get('width')
    if w is None or abs(w - matt_pt) > 0.05:
        continue
    dashes = d_.get('dashes')
    is_dashed = dashes and dashes != '[] 0'
    for item in d_.get('items', []):
        if item[0] != 'l':
            continue
        p0, p1 = item[1], item[2]
        if abs(p0.x - p1.x) > 0.3:
            continue
        length = abs(p0.y - p1.y)
        if length < 10.0:
            continue
        if abs(p0.x - TARGET_X) > 20:
            continue
        print('  %s x=%.2f y0=%.2f y1=%.2f len=%.1f' % (
            'dashed' if is_dashed else 'solid',
            p0.x, min(p0.y, p1.y), max(p0.y, p1.y), length))

print()
print('=== horisontella dashed hjalplinjer (width=0.18mm), y nara 602 ===')
for d_ in page.get_drawings():
    w = d_.get('width')
    if w is None or abs(w - matt_pt) > 0.05:
        continue
    dashes = d_.get('dashes')
    if not dashes or dashes == '[] 0':
        continue
    for item in d_.get('items', []):
        if item[0] != 'l':
            continue
        p0, p1 = item[1], item[2]
        if abs(p0.y - p1.y) > 0.3:
            continue
        if abs(p0.y - TARGET_Y) > 20:
            continue
        print('  x0=%.2f x1=%.2f y=%.2f' % (min(p0.x, p1.x), max(p0.x, p1.x), p0.y))

print()
print('=== Alla horisontella dashed (overskadlig lista) ===')
for d_ in page.get_drawings():
    w = d_.get('width')
    if w is None or abs(w - matt_pt) > 0.05:
        continue
    dashes = d_.get('dashes')
    if not dashes or dashes == '[] 0':
        continue
    for item in d_.get('items', []):
        if item[0] != 'l':
            continue
        p0, p1 = item[1], item[2]
        if abs(p0.y - p1.y) > 0.3:
            continue
        print('  x0=%.2f x1=%.2f y=%.2f' % (min(p0.x, p1.x), max(p0.x, p1.x), p0.y))

print()
print('=== Textspans med y nara 602 ===')
for block in page.get_text('dict').get('blocks', []):
    for line in block.get('lines', []):
        for span in line.get('spans', []):
            bb = span.get('bbox')
            if not bb:
                continue
            if bb[1] - 20 < TARGET_Y < bb[3] + 20:
                txt = span.get('text', '').strip()
                print('  bbox=(%.1f,%.1f,%.1f,%.1f) txt=%r' % (
                    bb[0], bb[1], bb[2], bb[3], txt))

print()
print('=== Nyckelplan/Planskiss zoner ===')
for block in page.get_text('dict').get('blocks', []):
    for line in block.get('lines', []):
        for span in line.get('spans', []):
            txt = span.get('text', '').strip()
            bb = span.get('bbox')
            if not bb:
                continue
            if txt.startswith('Planskiss 1:') or 'Nyckelplan' in txt:
                print('  txt=%r bbox=(%.1f,%.1f,%.1f,%.1f) zon=(%.1f,%.1f,%.1f,%.1f)' % (
                    txt, bb[0], bb[1], bb[2], bb[3],
                    bb[0] - 350, bb[1] - 200, bb[2] + 30, bb[3] + 200))

print()
print('Sida: %.2f x %.2f pt' % (page.rect.width, page.rect.height))

pix = page.get_pixmap(dpi=150)
pix.save('/Users/max/StartKlart/output/korningar/566b/bilder/valmat_15x10_blad1.png')
print('Bild sparad.')

# Beskar runt target
clip_mm = 40
clip_pt = clip_mm * pt_per_mm
clip = pymupdf.Rect(
    TARGET_X - clip_pt, TARGET_Y - clip_pt,
    TARGET_X + clip_pt, TARGET_Y + clip_pt)
pix2 = page.get_pixmap(dpi=300, clip=clip)
pix2.save('/Users/max/StartKlart/output/korningar/566b/bilder/valmat_15x10_blad1_zoom.png')
print('Zoom sparad.')
doc.close()
