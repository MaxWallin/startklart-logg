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
_BOTTEN = 1690.0
_FOT_Y = 1716.0
_MINSTA_SKALA = 0.82
_MINSTA_SKALA_EFTER = 0.72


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
    'efter': 'Efter startbeskedet',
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


def _utan_taggar(text):
    return _ren(text).replace('<b>', '').replace('</b>', '')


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
    r.ruta(0, 0, _W, 136, fyll=BLUED)
    r.text(80, 38, t['marke'], 'B', 18, HUVUD_LJUS)
    r.text_passa(80, 80, d.get('rubrik', ''), 'B', 38, 1080, WHITE, minst=24)
    r.text_passa(80, 114, '  \u00b7  '.join(d.get('undertext', [])), 'R', 18, 1080, HUVUD_TEXT, minst=12)
    x = 80.0
    for p in d.get('piller', []):
        w = r.bredd(p, 'S', 15) + 36
        r.ruta(x, 152, x + w, 186, r=17, fyll=BLUEL)
        r.text(x + 18, 169, p, 'S', 15, BLUED)
        x += w + 12
    filer = d.get('filer', [])
    m = d.get('montor', {})
    kontakt = [(m.get('namn'), 'S', 16, INK, None), (m.get('firma'), 'R', 15, INK, None),
               (m.get('telefon'), 'M', 15, BLUE, 'tel:'), (m.get('epost'), 'M', 15, BLUE, 'mailto:')]
    kontakt = [k for k in kontakt if k[0]]
    topp = 202.0
    h = max(59 + 25 * max(len(filer), 1), 59 + 25 * len(kontakt), 110)
    r.ruta(80, topp, 740, topp + h, r=14, fyll=WHITE, kant=LINE, tjock=1.5)
    r.text(106, topp + 28, t['fatt'], 'B', 18, INK)
    y = topp + 60
    for f in filer:
        r.bock(117, y, 9)
        r.text_passa(138, y, f, 'M', 15, 580, INK)
        y += 25
    if not d.get('fragor_doljd'):
        r.ruta(764, topp, 1160, topp + h, r=14, fyll=BLUEL)
        r.text_passa(790, topp + 28, t['fragor'], 'B', 18, 344, BLUED)
        y = topp + 60
        for text, vikt, storlek, farg, schema in kontakt:
            r.text_passa(790, y, text, vikt, storlek, 344, farg)
            if schema:
                mal = schema + (text.replace(' ', '') if schema == 'tel:' else text)
                r.lank(mal, 790, y - 11, 1134, y + 11)
            y += 25
    return topp + h + 24


def _sidhuvud_folj(r, d, t):
    r.ruta(0, 0, _W, 72, fyll=BLUED)
    r.text(80, 36, t['marke'], 'B', 18, HUVUD_LJUS)
    r.text_passa(1160, 36, '  \u00b7  '.join([d.get('rubrik', '')] + d.get('undertext', [])[-1:]),
                 'M', 15, 860, HUVUD_TEXT, ankare='r')
    return 104.0


def _tabell(r, x0, x1, y, tab, z):
    delning = x0 + (x1 - x0) * 0.48
    bv = delning - x0 - 36
    bh = x1 - delning - 36
    storlek = 14.5 * _f(z)
    rader = []
    for rad in tab.get('rader', []):
        vanster = r.bryt(_utan_taggar(rad[0]), 'R', storlek, bv)
        saknas = len(rad) > 2 and rad[2] == 'saknas'
        varden = rad[1] if isinstance(rad[1], (list, tuple)) else [rad[1]]
        hoger = []
        for v in varden:
            brist = saknas or (isinstance(v, dict) and bool(v.get('saknas')))
            text = v.get('text', '') if isinstance(v, dict) else v
            hoger.extend((x, brist) for x in r.bryt(_utan_taggar(text), 'S', storlek, bh))
        rader.append((vanster, hoger, saknas, (34 + (max(len(vanster), len(hoger)) - 1) * 20) * z))
    hh = 32 * z
    total = hh + sum(x[3] for x in rader)
    r.ruta(x0, y, x1, y + total, r=10, fyll=WHITE)
    r.ruta(x0, y, x1, y + hh, r=10, fyll=BLUEL)
    r.ruta(x0, y + hh / 2, x1, y + hh, fyll=BLUEL)
    huvud = tab.get('huvud', ('', ''))
    r.text(x0 + 18, y + hh / 2, huvud[0], 'S', 13.5 * _f(z), BLUED)
    r.text(delning + 18, y + hh / 2, huvud[1], 'S', 13.5 * _f(z), BLUED)
    yy = y + hh
    for vanster, hoger, saknas, hojd in rader:
        r.linje([(x0, yy), (x1, yy)], LINE, 1.0, rund=False)
        for i, rad in enumerate(vanster):
            r.text(x0 + 18, yy + (17 + i * 20) * z, rad, 'R', storlek, MUTE)
        for i, (rad, brist) in enumerate(hoger):
            r.text(delning + 18, yy + (17 + i * 20) * z, rad, 'S', storlek, AMBER if brist else INK)
        yy += hojd
    r.ruta(x0, y, x1, y + total, r=10, kant=LINE, tjock=1.5)
    return y + total


def _steg(r, y0, s, d, t, z):
    url = d.get('etjanst_url', '')
    har_lank = bool(s.get('lank') and url)
    bredd = 850 if har_lank else 1000
    r.text_passa(160, y0 + 22 * z, _utan_taggar(s.get('rubrik', '')), 'B', 20 * _f(z), bredd, INK)
    yy = y0 + 50 * z
    if s.get('text'):
        n = r.rik_text(160, yy, s['text'], 16.5 * _f(z), bredd, 24 * z)
        yy += 24 * z * n
    if har_lank:
        etikett = t['oppna'] + '  \u00b7  ' + doman(url)
        bw = max(340.0, r.bredd(etikett, 'S', 16 * _f(z)) + 60)
        r.ruta(160, yy - 4 * z, 160 + bw, yy + 36 * z, r=9, fyll=BLUE)
        r.text(160 + bw / 2, yy + 16 * z, etikett, 'S', 16 * _f(z), WHITE, ankare='m')
        r.lank(url, 160, yy - 4 * z, 160 + bw, yy + 36 * z)
        if s.get('utan_qr'):
            return yy + 44 * z
        qs = max(84.0, 96 * z)
        qx = 1160 - 10 - qs
        qy = y0 + 2 * z
        r.ruta(qx - 10, qy - 8, 1160, qy + qs + 26 * z, r=10, fyll=WHITE, kant=LINE, tjock=1.5)
        r.qr(url, qx, qy, qs)
        r.text(qx + qs / 2, qy + qs + 13 * z, t['skanna'], 'M', 11 * _f(z), MUTE, ankare='m')
        r.lank(url, qx - 10, qy - 8, 1160, qy + qs + 26 * z)
        return max(yy + 44 * z, y0 + 120 * z)
    if s.get('tabell'):
        return _tabell(r, 160, 1160, yy - 6 * z, s['tabell'], z) + 2 * z
    return yy


def _noter(r, y, noter, t, z):
    rader = [r.bryt(_utan_taggar(n), 'R', 14.5 * _f(z), 980) for n in noter]
    h = (50 + sum(len(x) * 22 + 6 for x in rader)) * z
    r.ruta(80, y, 1160, y + h, r=14, fyll=AMBERL, kant=AMBERK, tjock=1.5)
    r.text(106, y + 26 * z, t['veta'], 'B', 16 * _f(z), AMBER)
    yy = y + 54 * z
    for grupp in rader:
        r.cirkel(114, yy, 3 * z, fyll=AMBER)
        for i, rad in enumerate(grupp):
            r.text(132, yy + i * 22 * z, rad, 'R', 14.5 * _f(z), INK)
        yy += (len(grupp) * 22 + 6) * z
    return y + h


def _efter(r, y, punkter, t, z):
    rader = [r.bryt(_utan_taggar(p), 'R', 12 * _f(z), 980) for p in punkter]
    h = (28 + sum(len(x) * 16 + 2 for x in rader)) * z
    r.ruta(80, y, 1160, y + h, r=14, fyll=PANEL, kant=LINE, tjock=1.5)
    r.text(106, y + 15 * z, t['efter'], 'B', 13 * _f(z), BLUED)
    yy = y + 32 * z
    for i, grupp in enumerate(rader):
        r.cirkel(118, yy + 2 * z, 7 * z, fyll=BLUE)
        r.text(118, yy + 2 * z, str(i + 1), 'B', 9 * _f(z), WHITE, ankare='m')
        for j, rad in enumerate(grupp):
            r.text(136, yy + j * 16 * z, rad, 'R', 12 * _f(z), INK)
        yy += (len(grupp) * 16 + 2) * z
    return y + h


def _tidslinje(r, y, punkter, t, z):
    n = len(punkter)
    x0, x1 = 170.0, 1070.0
    dx = (x1 - x0) / max(n - 1, 1)
    brutna = [r.bryt(p, 'S', 13.5 * _f(z), dx - 16) for p in punkter]
    extra = (max(len(b) for b in brutna) - 1) * 17 * z if brutna else 0
    h = 108 * z + extra
    r.ruta(80, y, 1160, y + h, r=14, fyll=PANEL, kant=LINE, tjock=1.0)
    r.text(106, y + 26 * z, t['sen'], 'B', 18 * _f(z), INK)
    r.linje([(x0, y + 60 * z), (x1, y + 60 * z)], LINE, 3.0 * z)
    for i, rader in enumerate(brutna):
        cx = x0 + i * dx
        if i == 0:
            r.bock(cx, y + 60 * z, 12 * z, BLUE)
        else:
            r.cirkel(cx, y + 60 * z, 12 * z, fyll=WHITE, kant=BLUE, tjock=2.5 * z)
            r.text(cx, y + 60 * z, str(i + 1), 'S', 11.5 * _f(z), BLUE, ankare='m')
        for j, rad in enumerate(rader):
            r.text(cx, y + (88 + j * 17) * z, rad, 'S', 13.5 * _f(z), INK, ankare='m')
    return y + h


def _stegmarken(r, marken, y_topp, y_botten, fran_ovan, fortsatter, z):
    if not marken:
        return
    start = y_topp if fran_ovan else marken[0][0]
    slut = y_botten if fortsatter else marken[-1][0]
    if slut > start:
        r.linje([(112, start), (112, slut)], LINE, 3.0)
    for cy, nr in marken:
        r.cirkel(112, cy, 22 * z, fyll=BLUE)
        r.text(112, cy, str(nr), 'B', 20 * _f(z), WHITE, ankare='m')


def _sidfot(r, d, t, sida, antal):
    r.text_passa(80, _FOT_Y, d.get('fotnot', ''), 'R', 13, 930, MUTE)
    r.text(1160, _FOT_Y, t['sida'] % (sida, antal), 'R', 13, MUTE, ankare='r')


def _f(z):
    return 1.0 - (1.0 - z) * 0.5


def _hojd(r, funktion, *args):
    r.torr = True
    h = funktion(r, 0.0, *args)
    r.torr = False
    return h


def _mellan(s, z):
    return (18 if s.get('tabell') else 12) * z


def _slutblock(d):
    block = []
    if d.get('noter'):
        block.append((_noter, d['noter']))
    if d.get('efter_startbesked'):
        block.append((_efter, d['efter_startbesked']))
    if d.get('tidslinje'):
        block.append((_tidslinje, d['tidslinje']))
    return block


def _matt(r, d, t, z):
    hojder = [_hojd(r, _steg, s, d, t, z) + _mellan(s, z) for s in d.get('steg', [])]
    slut = 6 * z + sum(_hojd(r, fn, data, t, z) + 16 * z for fn, data in _slutblock(d))
    return hojder, slut


def _valj_skala(r, d, t, plats):
    minsta = _MINSTA_SKALA_EFTER if d.get('efter_startbesked') else _MINSTA_SKALA
    z = 1.0
    while z >= minsta - 0.001:
        hojder, slut = _matt(r, d, t, z)
        if sum(hojder) + slut - 16 * z <= plats:
            return z, True
        z -= 0.01
    return 1.0, False


def _valj_brytning(hojder, slut, plats1, plats2):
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
    r.torr = True
    y = _sidhuvud_forsta(r, d, t)
    r.torr = False
    z, en_sida = _valj_skala(r, d, t, _BOTTEN - y)
    _sidhuvud_forsta(r, d, t)
    topp = y
    marken = []
    fran_ovan = False
    steg = d.get('steg', [])
    block = _slutblock(d)
    hojder, slut = _matt(r, d, t, z)
    brytning = None if en_sida else _valj_brytning(hojder, slut, _BOTTEN - y, _BOTTEN - 104.0)
    for i, s in enumerate(steg):
        full = (not en_sida) and y + hojder[i] - _mellan(s, z) > _BOTTEN
        if marken and (i == brytning or full):
            _stegmarken(r, marken, topp, y - 12 * z, fran_ovan, True, z)
            _sidfot(r, d, t, sida, antal)
            c.showPage()
            sida += 1
            y = _sidhuvud_folj(r, d, t)
            topp = y - 12
            marken = []
            fran_ovan = True
        marken.append((y + 22 * z, i + 1))
        y = _steg(r, y, s, d, t, z) + _mellan(s, z)
    _stegmarken(r, marken, topp, y, fran_ovan, False, z)
    y += 6 * z
    for funktion, data in block:
        h = _hojd(r, funktion, data, t, z)
        if (not en_sida) and y + h > _BOTTEN + 8:
            _sidfot(r, d, t, sida, antal)
            c.showPage()
            sida += 1
            y = _sidhuvud_folj(r, d, t)
        y = funktion(r, y, data, t, z) + 16 * z
    _sidfot(r, d, t, sida, antal)
    c.showPage()
    return sida, z


def rita_kundguide(sokvag, d, font_dir=None):
    f = ladda_typsnitt(font_dir)
    prov = _canvas.Canvas(BytesIO(), pagesize=A4)
    antal, z = _rita(prov, d, f, 1)
    c = _canvas.Canvas(sokvag, pagesize=A4)
    c.setTitle(d.get('rubrik', ''))
    c.setAuthor('StartKlart')
    _rita(c, d, f, antal)
    c.save()
    return {'sidor': antal, 'skala': round(z, 2), 'textskala': round(_f(z), 2)}
