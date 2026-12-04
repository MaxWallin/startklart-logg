# -*- coding: utf-8 -*-
'''Skiss av schematisk sektion A-A for Lahall 12:9.

Indata: output/exempelpaket_760/indata.json.
Resultat: output/korningar/766/sektion_skiss.png.
Fristaende skript - importerar inte fran startklart/. Enbart matplotlib.
'''
import json
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


ROT = os.path.dirname(os.path.abspath(__file__))
INDATA_PATH = os.path.abspath(
    os.path.join(ROT, '..', '..', 'exempelpaket_760', 'indata.json')
)
OUT = os.path.join(ROT, 'sektion_skiss.png')


def _lade_indata():
    with open(INDATA_PATH, encoding='utf-8') as fh:
        return json.load(fh)


def _rita(d):
    bredd = float(d['byggnad_langd_bredd_m'][1])
    sym = float(d['ny_obb']['sym_fran_langsida_m'])
    cc = float(d['ny_obb']['cc_skorsten_nock_m'])
    vagghojd = float(d['indata_11_23']['vagghojd_m'])
    lut = math.radians(float(d['indata_11_23']['taklutning_grader']))
    rror_d_mm = float(d['indata_11_23']['rokror_diameter_mm'])
    rror_d_m = rror_d_mm / 1000.0

    nock = vagghojd + (bredd / 2.0) * math.tan(lut)
    overt = 1.0
    sk_topp = max(nock + overt, nock + 0.0)
    if sk_topp < nock:
        sk_topp = nock + 0.3

    bjalklag_t = 0.20
    takisol_t = 0.40
    pap_w_mm = 420.0
    pap_h_mm = 297.0
    fig = plt.figure(figsize=(pap_w_mm / 25.4, pap_h_mm / 25.4))

    # Fast rita-area: 60 mm marg vanster, 40 mm hoger, 50 mm topp, 50 mm bot
    ax = fig.add_axes([60.0 / pap_w_mm, 60.0 / pap_h_mm,
                       (pap_w_mm - 100.0) / pap_w_mm,
                       (pap_h_mm - 110.0) / pap_h_mm])

    mm_per_m = 20.0  # skala 1:50 for en tydlig skiss
    ax.set_xlim(-1.0, bredd + 1.5)
    ax.set_ylim(-0.6, sk_topp + 1.2)
    ax.set_aspect('equal')
    ax.axis('off')

    # Marklinje
    ax.plot([-0.8, bredd + 0.8], [0.0, 0.0],
            color='#1b7a1b', linewidth=2)

    # Golv platta (-0.15 .. 0.0)
    ax.fill([0, bredd, bredd, 0], [-0.15, -0.15, 0, 0],
            color='#bbbbbb', edgecolor='black', linewidth=0.5)
    ax.text(bredd / 2.0, -0.08, 'Platta +0,00',
            ha='center', va='center', fontsize=6)

    # Ytterv\u00e4ggar (0.20 m tjocklek)
    wt = 0.20
    ax.fill([0, wt, wt, 0],
            [0, 0, vagghojd, vagghojd],
            color='#e5c07b', edgecolor='black', linewidth=0.5)
    ax.fill([bredd - wt, bredd, bredd, bredd - wt],
            [0, 0, vagghojd, vagghojd],
            color='#e5c07b', edgecolor='black', linewidth=0.5)

    # Overbjalklag + takisolering (kallvind)
    ax.fill([wt, bredd - wt, bredd - wt, wt],
            [vagghojd - bjalklag_t, vagghojd - bjalklag_t,
             vagghojd, vagghojd],
            color='#d8d8d8', edgecolor='black', linewidth=0.3)
    ax.text(bredd / 2.0, vagghojd - bjalklag_t / 2.0,
            'Overbjalklag 200 mm (antagande)',
            ha='center', va='center', fontsize=6)
    ax.fill([wt, bredd - wt, bredd - wt, wt],
            [vagghojd, vagghojd, vagghojd + takisol_t,
             vagghojd + takisol_t],
            color='#f3e4a8', alpha=0.6, edgecolor='#aaaaaa',
            linewidth=0.3, hatch='....')
    ax.text(bredd / 2.0, vagghojd + takisol_t / 2.0,
            'Takisolering 400 mm (antagande)',
            ha='center', va='center', fontsize=5, color='#555555')

    # Tak (sadeltak)
    ax.fill([0, bredd / 2.0, bredd],
            [vagghojd, nock, vagghojd],
            color='#8c8c8c', alpha=0.8, edgecolor='black', linewidth=0.5)
    # Taktackning (ett tunt skikt ovanfor)
    ax.plot([0, bredd / 2.0, bredd],
            [vagghojd + 0.05, nock + 0.05, vagghojd + 0.05],
            color='#555555', linewidth=1.0)
    ax.text(bredd / 2.0 - 0.05, nock + 0.15, 'Taktackning (lertegel)',
            ha='center', va='bottom', fontsize=5)

    # Eldstad (box) vid langsida y=0
    eld_w = 0.6
    eld_h = 1.0
    eld_x = sym - eld_w / 2.0
    ax.add_patch(mpatches.Rectangle(
        (eld_x, 0), eld_w, eld_h,
        facecolor='#ff6b00', edgecolor='#8B3A00', linewidth=1.5))
    ax.text(sym, eld_h / 2.0, 'Eldstad',
            ha='center', va='center', fontsize=7, color='white',
            weight='bold')

    # R\u00f6kkanal fran eldstad upp genom overbjalklag och tak till mynning
    rk_x = sym
    rk_half = rror_d_m / 2.0 + 0.04
    kanal_bot = eld_h - 0.05
    kanal_top = sk_topp
    ax.fill([rk_x - rk_half, rk_x + rk_half, rk_x + rk_half, rk_x - rk_half],
            [kanal_bot, kanal_bot, kanal_top, kanal_top],
            color='#9CA3AF', edgecolor='#374151', linewidth=1.2)
    ax.text(rk_x + rk_half + 0.1, (kanal_bot + kanal_top) / 2.0,
            u'\u00d8 %d mm' % int(rror_d_mm),
            fontsize=5, va='center')

    # Genomforingsetiketter
    ax.plot([rk_x - rk_half - 0.15, rk_x + rk_half + 0.15],
            [vagghojd - bjalklag_t, vagghojd - bjalklag_t],
            color='#d33', linewidth=0.8)
    ax.text(rk_x + rk_half + 0.5, vagghojd - bjalklag_t,
            u'Genomforing bjalklag: 50 mm till brannbart\n'
            u'(tillverkarens anvisning)',
            fontsize=5, va='center', color='#d33')

    # Yttertakets ovansida vid rk_x (sadeltak -> h\u00f6jd pa taktack-linjen)
    y_tak_vid_rk = vagghojd + (bredd / 2.0 - abs(bredd / 2.0 - rk_x)) * math.tan(lut) \
        if bredd > 0 else nock
    ax.plot([rk_x - rk_half - 0.15, rk_x + rk_half + 0.15],
            [y_tak_vid_rk + 0.05, y_tak_vid_rk + 0.05],
            color='#d33', linewidth=0.8)
    ax.text(rk_x + rk_half + 0.5, y_tak_vid_rk + 0.05,
            u'Genomforing tak: G(x) / EI30-EI60\n'
            u'(BFS 2024:7 4:19)',
            fontsize=5, va='center', color='#d33')

    # Mattkedja vanster: mynning over taktackning
    kedja_x = -0.5
    ax.annotate('', xy=(kedja_x, sk_topp), xytext=(kedja_x, y_tak_vid_rk + 0.05),
                arrowprops=dict(arrowstyle='<->', color='black', lw=0.7))
    ax.text(kedja_x - 0.1, (sk_topp + y_tak_vid_rk + 0.05) / 2.0,
            '%.1f m over\ntaktackning' % overt,
            fontsize=5, ha='right', va='center')

    # Mattkedja vanster: mynning relativt nock
    kedja_x2 = -0.9
    ax.annotate('', xy=(kedja_x2, sk_topp), xytext=(kedja_x2, nock),
                arrowprops=dict(arrowstyle='<->', color='red', lw=0.7))
    delta_nock = sk_topp - nock
    ax.text(kedja_x2 - 0.1,
            (sk_topp + nock) / 2.0,
            u'%+.1f m\u00f6ver nock' % delta_nock,
            fontsize=5, ha='right', va='center', color='red')

    # Horisontellt avstand till nock (cc)
    ax.annotate('', xy=(rk_x, sk_topp + 0.6), xytext=(bredd / 2.0, sk_topp + 0.6),
                arrowprops=dict(arrowstyle='<->', color='#444', lw=0.6))
    ax.text((rk_x + bredd / 2.0) / 2.0, sk_topp + 0.7,
            '%.2f m till nock' % cc,
            fontsize=5, ha='center', color='#444')

    # Stag-not
    ax.text(bredd + 0.9, sk_topp - 0.2,
            u'Fristaende > 1,8 m -> stag/\narbetsplattform (NVI 3000)',
            fontsize=5, color='#555555', va='top')

    # V\u00e4ggh\u00f6jd + nockh\u00f6jd till h\u00f6ger
    ax.annotate('', xy=(bredd + 0.5, 0), xytext=(bredd + 0.5, vagghojd),
                arrowprops=dict(arrowstyle='<->', color='black', lw=0.7))
    ax.text(bredd + 0.6, vagghojd / 2.0, u'V\u00e4gg\n%.2f m' % vagghojd,
            fontsize=5, va='center')
    ax.annotate('', xy=(bredd + 1.1, 0), xytext=(bredd + 1.1, nock),
                arrowprops=dict(arrowstyle='<->', color='red', lw=0.7))
    ax.text(bredd + 1.2, nock / 2.0, u'Nock\n%.2f m' % nock,
            fontsize=5, va='center', color='red')

    # A-A text
    ax.text(0, -0.45, 'A', fontsize=12, weight='bold', ha='center')
    ax.text(bredd, -0.45, 'A', fontsize=12, weight='bold', ha='center')

    # Titelblock A3 nedre hogra hornet
    tb_w = 180.0
    tb_h = 48.0
    tb_x = pap_w_mm - 10.0 - tb_w
    tb_y = 10.0
    fig.patches.append(mpatches.Rectangle(
        (tb_x / pap_w_mm, tb_y / pap_h_mm),
        tb_w / pap_w_mm, tb_h / pap_h_mm,
        transform=fig.transFigure,
        edgecolor='black', facecolor='white', linewidth=0.5))
    fig.text((tb_x + 10) / pap_w_mm, (tb_y + tb_h - 8) / pap_h_mm,
             'StartKlart', weight='bold', fontsize=12)
    fig.text((tb_x + 10) / pap_w_mm, (tb_y + tb_h - 18) / pap_h_mm,
             'SEKTIONSRITNING', weight='bold', fontsize=10)
    fig.text((tb_x + 10) / pap_w_mm, (tb_y + tb_h - 25) / pap_h_mm,
             'Anmalan - installation av eldstad', fontsize=7)
    fig.text((tb_x + 10) / pap_w_mm, (tb_y + 20) / pap_h_mm,
             'Fastighet: %s' % d.get('fastighet', ''), fontsize=7)
    fig.text((tb_x + 10) / pap_w_mm, (tb_y + 12) / pap_h_mm,
             'Innehall: Schematisk sektion A-A   Skala 1:50 (skiss)',
             fontsize=6)
    fig.text((tb_x + 10) / pap_w_mm, (tb_y + 4) / pap_h_mm,
             'Ritnings-nr: S-01   Blad 1 / 1', fontsize=6)

    fig.text(0.5, 0.95,
             'Schematisk sektion A-A (skiss, inte productionsritning)',
             ha='center', va='top', fontsize=11, weight='bold')
    fig.text(0.5, 0.92,
             '%s - skala 1:50' % d.get('fastighet', ''),
             ha='center', va='top', fontsize=8)

    fig.savefig(OUT, dpi=220)
    plt.close(fig)
    return OUT


def main():
    d = _lade_indata()
    out = _rita(d)
    print(out)
    print('OK')


if __name__ == '__main__':
    main()
