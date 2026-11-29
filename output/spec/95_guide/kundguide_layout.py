import os
import re
from io import BytesIO
from urllib.parse import urlparse

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as _canvas

_W = 1240.0
_K = A4[0] / _W
_H = A4[1] / _K
_BOTTEN = 1672.0
_FOT_Y = 1716.0


def _rgb(r, g, b):
    return (r / 255.0, g / 255.0, b / 255.0)


BLUE = _rgb(21, 82, 125)
BLUED = _rgb(14, 63, 99)
BLUEL = _rgb(238, 243, 248)
WHITE = _rgb(255, 255, 255)
INK = _rgb(24, 33, 47)
MUTE = _rgb(98, 110, 128)
LINE = _rgb(214, 221, 230)
GREEN = _rgb(22, 140, 84)
AMBER = _rgb(180, 83, 9)
AMBERL = _rgb(255, 247, 232)
AMBERK = _rgb(240, 214, 170)
PANEL = _rgb(248, 250, 252)
HUVUD_LJUS = _rgb(190, 210, 228)
HUVUD_TEXT = _rgb(214, 226, 238)

_TEXTER = {
    'fatt': 'Det h\u00e4r har du f\u00e5tt i mejlet',
    'fragor': 'Fr\u00e5gor? Kontakta din mont\u00f6r',
    'oppna': '\u00d6ppna e-tj\u00e4nsten',
    'skanna': 'Skanna med mobilen',
    'sen': 'Vad h\u00e4nder sen?',
    'veta': 'Bra att veta',
    'sida': 'Sida %d av %d',
    'marke': 'StartKlart',
}

_VIKTER = (('R', 'Inter-Regular.ttf'), ('M', 'Inter-Medium.ttf'),
           ('S', 'Inter-SemiBold.ttf'), ('B', 'Inter-Bold.ttf'))
_RESERV = {'R': 'Helvetica', 'M': 'Helvetica', 'S': 'Helvetica-Bold', 'B': 'Helvetica-Bold'}


def typsnittsmapp():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')


def ladda_typsnitt(font_dir=None):
    font_dir = font_dir or typsnittsmapp()
    ut = {}
    for nyckel, fil in _VIKTER:
        namn = 'SK' + fil[:-4]
        sokvag = os.path.join(font_dir, fil)
        if namn in pdfmetrics.getRegisteredFontNames():
            ut[nyckel] = namn
        elif os.path.exists(sokvag):
            pdfmetrics.registerFont(TTFont(namn, sokvag))
            ut[nyckel] = namn
        else:
            ut[nyckel] = _RESERV[nyckel]
    return ut


def _ren(text):
    text = re.sub(r'<br\s*/?>', ' ', text or '')
    text = re.sub(r'</?(?!b>|/b>)[a-zA-Z][^>]*>', '', text)
    for a, b in (('&amp;', '&'), ('&lt;', '<'), ('&gt;', '>'), ('&nbsp;', ' ')):
        text = text.replace(a, b)
    return text


def _ord_med_fetstil(text):
    ut = []
    fet = False
    mellanrum = True
    for bit in re.split(r'(<b>|</b>)', _ren(text)):
        if bit == '<b>':
            fet = True
        elif bit == '</b>':
            fet = False
        else:
            for del_ in re.findall(r'\S+|\s+', bit):
                if del_.isspace():
                    mellanrum = True
                else:
                    ut.append((del_, fet, mellanrum))
                    mellanrum = False
    return ut


def doman(url):
    host = urlparse(url or '').netloc
    return host[4:] if host.startswith('www.') else host


class _Rit:
    def __init__(self, c, f):
        self.c = c
        self.f = f
        self.torr = False

    def X(self, x):
        return x * _K

    def Y(self, y):
        return (_H - y) * _K

    def bredd(self, text, vikt, storlek):
        return pdfmetrics.stringWidth(text, self.f[vikt], storlek * _K) / _K

    def ruta(self, x0, y0, x1, y1, r=0, fyll=None, kant=None, tjock=1.0):
        if self.torr:
            return
        c = self.c
        if fyll:
            c.setFillColorRGB(*fyll)
        if kant:
            c.setStrokeColorRGB(*kant)
            c.setLineWidth(tjock * _K)
        args = (self.X(x0), self.Y(y1), (x1 - x0) * _K, (y1 - y0) * _K)
        if r:
            c.roundRect(*args, radius=r * _K, stroke=1 if kant else 0, fill=1 if fyll else 0)
        else:
            c.rect(*args, stroke=1 if kant else 0, fill=1 if fyll else 0)

    def linje(self, punkter, farg, tjock=1.0, rund=True):
        if self.torr:
            return
        c = self.c
        c.setStrokeColorRGB(*farg)
        c.setLineWidth(tjock * _K)
        c.setLineCap(1 if rund else 0)
        c.setLineJoin(1)
        p = c.beginPath()
        p.moveTo(self.X(punkter[0][0]), self.Y(punkter[0][1]))
        for x, y in punkter[1:]:
            p.lineTo(self.X(x), self.Y(y))
        c.drawPath(p, stroke=1, fill=0)

    def cirkel(self, cx, cy, r, fyll=None, kant=None, tjock=1.0):
        if self.torr:
            return
        c = self.c
        if fyll:
            c.setFillColorRGB(*fyll)
        if kant:
            c.setStrokeColorRGB(*kant)
            c.setLineWidth(tjock * _K)
        c.circle(self.X(cx), self.Y(cy), r * _K, stroke=1 if kant else 0, fill=1 if fyll else 0)

    def bock(self, cx, cy, r=11, farg=GREEN):
        self.cirkel(cx, cy, r, fyll=farg)
        self.linje([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38),
                    (cx + r * 0.5, cy - r * 0.35)], WHITE, tjock=max(2.0, r * 0.2))

    def text(self, x, y, text, vikt, storlek, farg=INK, ankare='l'):
        if self.torr:
            return
        c = self.c
        c.setFillColorRGB(*farg)
        c.setFont(self.f[vikt], storlek * _K)
        bas = self.Y(y + storlek * 0.36)
        if ankare == 'm':
            c.drawCentredString(self.X(x), bas, text)
        elif ankare == 'r':
            c.drawRightString(self.X(x), bas, text)
        else:
            c.drawString(self.X(x), bas, text)

    def text_passa(self, x, y, text, vikt, storlek, maxbredd, farg=INK, ankare='l', minst=9.0):
        while storlek > minst and self.bredd(text, vikt, storlek) > maxbredd:
            storlek -= 0.5
        self.text(x, y, text, vikt, storlek, farg, ankare)

    def bryt(self, text, vikt, storlek, maxbredd):
        rader = []
        rad = ''
        for o in (text or '').split():
            prov = (rad + ' ' + o).strip()
            if rad and self.bredd(prov, vikt, storlek) > maxbredd:
                rader.append(rad)
                rad = o
            else:
                rad = prov
        if rad:
            rader.append(rad)
        return rader or ['']

    def rik_text(self, x, y, text, storlek, maxbredd, radhojd, farg=INK):
        mellan = self.bredd(' ', 'R', storlek)
        grupper = []
        for o, fet, fore in _ord_med_fetstil(text):
            ow = self.bredd(o, 'S' if fet else 'R', storlek)
            if fore or not grupper:
                grupper.append([])
            grupper[-1].append((o, fet, ow))
        rader = [[]]
        w = 0.0
        for g in grupper:
            gw = sum(b[2] for b in g)
            if rader[-1] and w + mellan + gw > maxbredd:
                rader.append([])
                w = 0.0
            if rader[-1]:
                w += mellan
            for o, fet, ow in g:
                rader[-1].append((o, fet, w))
                w += ow
        for i, rad in enumerate(rader):
            for o, fet, dx in rad:
                self.text(x + dx, y + i * radhojd, o, 'S' if fet else 'R', storlek, farg)
        return len(rader)

    def lank(self, url, x0, y0, x1, y1):
        if self.torr or not url:
            return
        self.c.linkURL(url, (self.X(x0), self.Y(y1), self.X(x1), self.Y(y0)), relative=0)

    def qr(self, url, x, y, sida):
        if self.torr or not url:
            return
        w = QrCodeWidget(url, barLevel='M')
        w.barBorder = 0
        b = w.getBounds()
        s = sida * _K
        d = Drawing(s, s, transform=[s / (b[2] - b[0]), 0, 0, s / (b[3] - b[1]), 0, 0])
        d.add(w)
        renderPDF.draw(d, self.c, self.X(x), self.Y(y + sida))


def _sidhuvud_forsta(r, d, t):
    r.ruta(0, 0, _W, 176, fyll=BLUED)
    r.text(80, 50, t['marke'], 'B', 20, HUVUD_LJUS)
    r.text_passa(80, 100, d.get('rubrik', ''), 'B', 42, 1080, WHITE, minst=26)
    r.text_passa(80, 146, '  \u00b7  '.join(d.get('undertext', [])), 'R', 19, 1080, HUVUD_TEXT, minst=13)
    x = 80.0
    for p in d.get('piller', []):
        w = r.bredd(p, 'S', 16) + 40
        r.ruta(x, 196, x + w, 234, r=19, fyll=BLUEL)
        r.text(x + 20, 215, p, 'S', 16, BLUED)
        x += w + 14
    filer = d.get('filer', [])
    m = d.get('montor', {})
    kontakt = [(m.get('namn'), 'S', 17, INK, None), (m.get('firma'), 'R', 16, INK, None),
               (m.get('telefon'), 'M', 16, BLUE, 'tel:'), (m.get('epost'), 'M', 16, BLUE, 'mailto:')]
    kontakt = [k for k in kontakt if k[0]]
    h = max(64 + 28 * max(len(filer), 1), 72 + 28 * len(kontakt), 120)
    r.ruta(80, 254, 740, 254 + h, r=14, fyll=WHITE, kant=LINE, tjock=1.5)
    r.text(108, 284, t['fatt'], 'B', 19, INK)
    y = 320.0
    for f in filer:
        r.bock(120, y, 10)
        r.text_passa(142, y, f, 'M', 16, 570, INK)
        y += 28
    r.ruta(764, 254, 1160, 254 + h, r=14, fyll=BLUEL)
    r.text_passa(792, 284, t['fragor'], 'B', 19, 340, BLUED)
    y = 320.0
    for text, vikt, storlek, farg, schema in kontakt:
        r.text_passa(792, y, text, vikt, storlek, 340, farg)
        if schema:
            mal = schema + (text.replace(' ', '') if schema == 'tel:' else text)
            r.lank(mal, 792, y - 12, 1132, y + 12)
        y += 28
    return 254 + h + 28


def _sidhuvud_folj(r, d, t):
    r.ruta(0, 0, _W, 72, fyll=BLUED)
    r.text(80, 36, t['marke'], 'B', 18, HUVUD_LJUS)
    r.text_passa(1160, 36, '  \u00b7  '.join([d.get('rubrik', '')] + d.get('undertext', [])[-1:]),
                 'M', 15, 860, HUVUD_TEXT, ankare='r')
    return 108.0


def _tabell(r, x0, x1, y, tab):
    delning = x0 + (x1 - x0) * 0.48
    bv = delning - x0 - 36
    bh = x1 - delning - 36
    storlek = 15.5
    rader = []
    for rad in tab.get('rader', []):
        vanster = r.bryt(rad[0], 'R', storlek, bv)
        saknas = len(rad) > 2 and rad[2] == 'saknas'
        varden = rad[1] if isinstance(rad[1], (list, tuple)) else [rad[1]]
        hoger = []
        for v in varden:
            hoger.extend(r.bryt(v, 'S', storlek, bh))
        rader.append((vanster, hoger, saknas, 40 + (max(len(vanster), len(hoger)) - 1) * 24))
    total = 36 + sum(x[3] for x in rader)
    r.ruta(x0, y, x1, y + total, r=10, fyll=WHITE)
    r.ruta(x0, y, x1, y + 36, r=10, fyll=BLUEL)
    r.ruta(x0, y + 18, x1, y + 36, fyll=BLUEL)
    huvud = tab.get('huvud', ('', ''))
    r.text(x0 + 18, y + 18, huvud[0], 'S', 14, BLUED)
    r.text(delning + 18, y + 18, huvud[1], 'S', 14, BLUED)
    yy = y + 36
    for vanster, hoger, saknas, hojd in rader:
        r.linje([(x0, yy), (x1, yy)], LINE, 1.0, rund=False)
        for i, rad in enumerate(vanster):
            r.text(x0 + 18, yy + 20 + i * 24, rad, 'R', storlek, MUTE)
        for i, rad in enumerate(hoger):
            r.text(delning + 18, yy + 20 + i * 24, rad, 'S', storlek, AMBER if saknas else INK)
        yy += hojd
    r.ruta(x0, y, x1, y + total, r=10, kant=LINE, tjock=1.5)
    return y + total


def _steg(r, y0, s, d, t):
    url = d.get('etjanst_url', '')
    har_lank = bool(s.get('lank') and url)
    r.text_passa(160, y0 + 24, _ren(s.get('rubrik', '')).replace('<b>', '').replace('</b>', ''),
                 'B', 21, 840 if har_lank else 1000, INK)
    yy = y0 + 58.0
    if s.get('text'):
        n = r.rik_text(160, yy, s['text'], 17, 840 if har_lank else 1000, 26)
        yy += 26 * n
    if har_lank:
        etikett = t['oppna'] + '  \u00b7  ' + doman(url)
        bw = max(360.0, r.bredd(etikett, 'S', 17) + 64)
        r.ruta(160, yy - 6, 160 + bw, yy + 38, r=10, fyll=BLUE)
        r.text(160 + bw / 2, yy + 16, etikett, 'S', 17, WHITE, ankare='m')
        r.lank(url, 160, yy - 6, 160 + bw, yy + 38)
        qx, qy, qs = 1040.0, y0 + 2.0, 112.0
        r.ruta(qx - 10, qy - 10, qx + qs + 10, qy + qs + 32, r=10, fyll=WHITE, kant=LINE, tjock=1.5)
        r.qr(url, qx, qy, qs)
        r.text(qx + qs / 2, qy + qs + 17, t['skanna'], 'M', 12, MUTE, ankare='m')
        r.lank(url, qx - 10, qy - 10, qx + qs + 10, qy + qs + 32)
        return max(yy + 48, y0 + 132)
    if s.get('tabell'):
        return _tabell(r, 160, 1160, yy - 4, s['tabell']) + 4
    return yy


def _noter(r, y, noter, t):
    rader = []
    for n in noter:
        rader.append(r.bryt(_ren(n).replace('<b>', '').replace('</b>', ''), 'R', 15.5, 980))
    h = 62 + sum(len(x) * 24 + 6 for x in rader)
    r.ruta(80, y, 1160, y + h, r=14, fyll=AMBERL, kant=AMBERK, tjock=1.5)
    r.text(108, y + 30, t['veta'], 'B', 17, AMBER)
    yy = y + 64.0
    for grupp in rader:
        r.cirkel(116, yy, 3, fyll=AMBER)
        for i, rad in enumerate(grupp):
            r.text(134, yy + i * 24, rad, 'R', 15.5, INK)
        yy += len(grupp) * 24 + 6
    return y + h


def _tidslinje(r, y, punkter, t):
    n = len(punkter)
    x0, x1 = 170.0, 1070.0
    dx = (x1 - x0) / max(n - 1, 1)
    brutna = [r.bryt(p, 'S', 14, dx - 16) for p in punkter]
    extra = (max(len(b) for b in brutna) - 1) * 18 if brutna else 0
    r.ruta(80, y, 1160, y + 128 + extra, r=14, fyll=PANEL, kant=LINE, tjock=1.0)
    r.text(108, y + 30, t['sen'], 'B', 19, INK)
    r.linje([(x0, y + 72), (x1, y + 72)], LINE, 3.0)
    for i, rader in enumerate(brutna):
        cx = x0 + i * dx
        if i == 0:
            r.bock(cx, y + 72, 13, BLUE)
        else:
            r.cirkel(cx, y + 72, 13, fyll=WHITE, kant=BLUE, tjock=2.5)
            r.text(cx, y + 72, str(i + 1), 'S', 12, BLUE, ankare='m')
        for j, rad in enumerate(rader):
            r.text(cx, y + 104 + j * 18, rad, 'S', 14, INK, ankare='m')
    return y + 128 + extra


def _stegmarken(r, marken, y_topp, y_botten, fran_ovan, fortsatter):
    if not marken:
        return
    start = y_topp if fran_ovan else marken[0][0]
    slut = y_botten if fortsatter else marken[-1][0]
    if slut > start:
        r.linje([(112, start), (112, slut)], LINE, 3.0)
    for cy, nr in marken:
        r.cirkel(112, cy, 24, fyll=BLUE)
        r.text(112, cy, str(nr), 'B', 22, WHITE, ankare='m')


def _sidfot(r, d, t, sida, antal):
    r.text_passa(80, _FOT_Y, d.get('fotnot', ''), 'R', 13, 930, MUTE)
    r.text(1160, _FOT_Y, t['sida'] % (sida, antal), 'R', 13, MUTE, ankare='r')


def _hojd(r, funktion, *args):
    r.torr = True
    h = funktion(r, 0.0, *args)
    r.torr = False
    return h


def _mellan(s):
    return 22 if s.get('tabell') else 18


def _slutblock(d):
    block = []
    if d.get('noter'):
        block.append((_noter, d['noter']))
    if d.get('tidslinje'):
        block.append((_tidslinje, d['tidslinje']))
    return block


def _valj_brytning(hojder, slut, plats1, plats2):
    if sum(hojder) + slut <= plats1:
        return None
    bast = None
    for k in range(1, len(hojder)):
        p1 = sum(hojder[:k])
        p2 = sum(hojder[k:]) + slut
        if p1 <= plats1 and p2 <= plats2:
            skillnad = abs(p1 / plats1 - p2 / plats2)
            if bast is None or skillnad < bast[0]:
                bast = (skillnad, k)
    return bast[1] if bast else None


def _rita(c, d, f, antal):
    t = dict(_TEXTER)
    t.update(d.get('texter', {}))
    r = _Rit(c, f)
    sida = 1
    y = _sidhuvud_forsta(r, d, t)
    topp = y
    marken = []
    fran_ovan = False
    steg = d.get('steg', [])
    block = _slutblock(d)
    hojder = [_hojd(r, _steg, s, d, t) + _mellan(s) for s in steg]
    slut = 8 + sum(_hojd(r, fn, data, t) + 20 for fn, data in block)
    brytning = _valj_brytning(hojder, slut, _BOTTEN - y, _BOTTEN - 108.0)
    for i, s in enumerate(steg):
        full = y + hojder[i] - _mellan(s) > _BOTTEN
        if marken and (i == brytning or full):
            _stegmarken(r, marken, topp, y - 18, fran_ovan, True)
            _sidfot(r, d, t, sida, antal)
            c.showPage()
            sida += 1
            y = _sidhuvud_folj(r, d, t)
            topp = y - 12
            marken = []
            fran_ovan = True
        marken.append((y + 24, i + 1))
        y = _steg(r, y, s, d, t) + _mellan(s)
    _stegmarken(r, marken, topp, y, fran_ovan, False)
    y += 8
    for funktion, data in block:
        h = _hojd(r, funktion, data, t)
        if y + h > _BOTTEN + 12:
            _sidfot(r, d, t, sida, antal)
            c.showPage()
            sida += 1
            y = _sidhuvud_folj(r, d, t)
        y = funktion(r, y, data, t) + 20
    _sidfot(r, d, t, sida, antal)
    c.showPage()
    return sida


def rita_kundguide(sokvag, d, font_dir=None):
    f = ladda_typsnitt(font_dir)
    prov = _canvas.Canvas(BytesIO(), pagesize=A4)
    antal = _rita(prov, d, f, 1)
    c = _canvas.Canvas(sokvag, pagesize=A4)
    c.setTitle(d.get('rubrik', ''))
    c.setAuthor('StartKlart')
    _rita(c, d, f, antal)
    c.save()
    return antal
