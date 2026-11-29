# -*- coding: utf-8 -*-
# Skiss for session 313: tre varianter av planritning med namngivet rum,
# ytterv\u00e4ggar 0,3 m och innerv\u00e4ggar 0,1 m. Dessutom en UI-skiss f\u00f6r
# hur rummet kan markeras. INGEN produktkod \u00e4ndras \u2014 vi importerar bara
# ritfunktioner (byggnad_poly, _nearest_wall_info) fr\u00e5n produktens
# generators och bygger ovanp\u00e5 dem.

import os
import math

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import geopandas as gpd
from shapely.geometry import Polygon as ShapelyPolygon
from shapely.affinity import translate

from startklart.generators.planritning_inomhus import (
    _draw_planritning_content, _nearest_wall_info,
)

UTREDNING = os.path.dirname(os.path.abspath(__file__))

FAST = [
    {
        'kod': '0117', 'trakt': 'MARGRETELUND', 'block': '13', 'enhet': '4',
        'fi_gpkg': 'data/fi_0117/fastighetsindelning_kn0117.gpkg',
        'byggnad_gpkg': 'data/byggnad_0117/byggnad_kn0117.gpkg',
    },
    {
        'kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9',
        'fi_gpkg': 'data/fi_0160/fastighetsindelning_kn0160.gpkg',
        'byggnad_gpkg': 'data/byggnad_0160/byggnad_kn0160.gpkg',
    },
]

YTTERV_T = 0.3
INNERV_T = 0.1


def hamta_byggnad(kod, trakt, block, enhet, fi_gpkg, byggnad_gpkg):
    gdf = gpd.read_file(fi_gpkg, layer='registerenhetsomradesyta')
    h = gdf[(gdf['trakt'] == trakt)
            & (gdf['block'].astype(str) == block)
            & (gdf['enhet'].astype(str) == enhet)]
    g = h.iloc[0].geometry
    byg = gpd.read_file(byggnad_gpkg, layer='byggnad')
    cand = byg[byg.geometry.intersects(g)]
    bostad = None
    for _, r in cand.iterrows():
        if 'Bostad' in str(r.get('andamal1', '')):
            poly = r.geometry
            if poly.geom_type == 'MultiPolygon':
                poly = max(poly.geoms, key=lambda p: p.area)
            if bostad is None or poly.area > bostad.area:
                bostad = poly
    return bostad


def _display_poly(poly):
    minx, miny, _, _ = poly.bounds
    coords = [(x - minx, y - miny) for x, y in poly.exterior.coords]
    return ShapelyPolygon(coords), coords


def _axis_normal(a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    L = math.hypot(dx, dy)
    return (-dy / L, dx / L)


def _offset_inat(coords, t):
    n = len(coords) - 1
    cx = sum(x for x, _ in coords[:-1]) / n
    cy = sum(y for _, y in coords[:-1]) / n
    out = []
    for i in range(n):
        a = coords[i]
        b = coords[(i + 1) % n]
        nx, ny = _axis_normal(a, b)
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        if (mid[0] + nx - cx) ** 2 + (mid[1] + ny - cy) ** 2 \
                > (mid[0] - cx) ** 2 + (mid[1] - cy) ** 2:
            nx, ny = -nx, -ny
        a2 = (a[0] + nx * t, a[1] + ny * t)
        b2 = (b[0] + nx * t, b[1] + ny * t)
        out.append((a2, b2))
    return out


def _hitta_langsta_vagg(display_coords):
    best = None
    best_len = 0
    n = len(display_coords) - 1
    for i in range(n):
        a = display_coords[i]
        b = display_coords[(i + 1) % n]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L > best_len:
            best_len = L
            best = (a, b, i)
    return best


def _rum_rektangel(display_poly, display_coords, inat_t, rum_bredd, rum_djup):
    cx = display_poly.centroid.x
    cy = display_poly.centroid.y
    a, b, idx = _hitta_langsta_vagg(display_coords)
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = _axis_normal(a, b)
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if (mid[0] + nx - cx) ** 2 + (mid[1] + ny - cy) ** 2 \
            > (mid[0] - cx) ** 2 + (mid[1] - cy) ** 2:
        nx, ny = -nx, -ny
    bredd = min(rum_bredd, max(L - 2 * inat_t - 0.5, 2.0))
    djup = rum_djup
    s0 = inat_t + 0.4
    p1 = (a[0] + ux * s0 + nx * inat_t, a[1] + uy * s0 + ny * inat_t)
    p2 = (p1[0] + ux * bredd, p1[1] + uy * bredd)
    p3 = (p2[0] + nx * djup, p2[1] + ny * djup)
    p4 = (p1[0] + nx * djup, p1[1] + ny * djup)
    return [p1, p2, p3, p4, p1], bredd, djup, (ux, uy), (nx, ny)


def _rita_ytterv_dubbel(ax, display_coords, inat_t):
    xs = [x for x, y in display_coords]
    ys = [y for x, y in display_coords]
    ax.fill(xs, ys, color='#F5F5DC', alpha=0.95, zorder=1)
    ax.plot(xs, ys, color='#222222', linewidth=2.6, zorder=3)
    for a2, b2 in _offset_inat(display_coords, inat_t):
        ax.plot([a2[0], b2[0]], [a2[1], b2[1]],
                color='#444444', linewidth=1.2, zorder=3)


def _rita_rum_innervaggar(ax, rum_coords):
    xs = [x for x, y in rum_coords]
    ys = [y for x, y in rum_coords]
    ax.plot(xs, ys, color='#000000', linewidth=1.6, zorder=4)


def _rita_rum_skuggning(ax, rum_coords):
    xs = [x for x, y in rum_coords]
    ys = [y for x, y in rum_coords]
    ax.fill(xs, ys, color='#CCCCCC', alpha=0.5, zorder=2)
    ax.plot(xs, ys, color='#555555', linewidth=1.1, linestyle=':', zorder=3)


def _rita_rumsnamn(ax, rum_coords, namn, visa_matt, bredd, djup, u_vec, n_vec):
    cx = sum(x for x, _ in rum_coords[:-1]) / 4
    cy = sum(y for _, y in rum_coords[:-1]) / 4
    vinkel_rad = math.atan2(u_vec[1], u_vec[0])
    vinkel_deg = math.degrees(vinkel_rad)
    if vinkel_deg > 90:
        vinkel_deg -= 180
    if vinkel_deg < -90:
        vinkel_deg += 180
    ax.text(cx, cy, namn, ha='center', va='center',
            fontsize=11, fontweight='bold', color='#111111',
            rotation=vinkel_deg, zorder=6)
    if visa_matt:
        ax.text(cx, cy - 0.4, '%.1f \u00d7 %.1f m' % (bredd, djup),
                ha='center', va='center',
                fontsize=8, color='#333333',
                rotation=vinkel_deg, zorder=6)


def _rita_eldstad(ax, pos, display_poly, bw, bh):
    ex, ey = pos
    eld_w = min(bw * 0.12, 0.7)
    eld_h = min(bh * 0.12, 0.7)
    rect = mpatches.FancyBboxPatch(
        (ex - eld_w / 2, ey - eld_h / 2), eld_w, eld_h,
        boxstyle='round,pad=0.03',
        facecolor='#FF6B00', edgecolor='#8B3A00', linewidth=2,
        zorder=5)
    ax.add_patch(rect)
    ax.text(ex, ey, 'Eldstad', ha='center', va='center',
            fontsize=8, fontweight='bold', color='white', zorder=6)
    circle = plt.Circle((ex, ey), 0.5, color='#FF4444',
                        fill=False, linestyle='--', linewidth=1.2, zorder=4)
    ax.add_patch(circle)
    dist, nx, ny = _nearest_wall_info(display_poly, ex, ey)
    ax.annotate('', xy=(nx, ny), xytext=(ex, ey),
                arrowprops=dict(arrowstyle='<->', color='#2244AA', lw=1.1),
                zorder=6)
    midx = (nx + ex) / 2
    midy = (ny + ey) / 2
    ax.text(midx, midy + bh * 0.035, '%.2f\u00a0m' % dist,
            ha='center', fontsize=6, color='#2244AA',
            bbox=dict(boxstyle='round,pad=0.15', facecolor='white',
                      edgecolor='#aaaaaa', alpha=0.85), zorder=7)


def _val_eldstad_pos(rum_coords):
    p1 = rum_coords[0]
    p2 = rum_coords[1]
    ex = (p1[0] + p2[0]) / 2
    ey = (p1[1] + p2[1]) / 2
    nx = (rum_coords[3][0] - rum_coords[0][0])
    ny = (rum_coords[3][1] - rum_coords[0][1])
    L = math.hypot(nx, ny)
    ex += (nx / L) * 0.55
    ey += (ny / L) * 0.55
    return (ex, ey)


def rita_variant(poly, kod, bet, variant, rumsnamn,
                 rum_bredd, rum_djup, out_png, out_pdf):
    display_poly, display_coords = _display_poly(poly)
    bw = display_poly.bounds[2]
    bh = display_poly.bounds[3]
    rum_coords, bredd, djup, u_vec, n_vec = _rum_rektangel(
        display_poly, display_coords, YTTERV_T, rum_bredd, rum_djup)
    eld_pos = _val_eldstad_pos(rum_coords)

    for fmt, path in (('png', out_png), ('pdf', out_pdf)):
        fig_w = max(bw * 0.9, 7)
        fig_h = max(bh * 0.9, 7)
        fig, ax = plt.subplots(1, 1, figsize=(fig_w, fig_h),
                               dpi=100 if fmt == 'png' else 150)
        _rita_ytterv_dubbel(ax, display_coords, YTTERV_T)
        if variant == 'V1':
            _rita_rum_innervaggar(ax, rum_coords)
            _rita_rumsnamn(ax, rum_coords, rumsnamn, True,
                           bredd, djup, u_vec, n_vec)
        elif variant == 'V2':
            _rita_rum_innervaggar(ax, rum_coords)
            _rita_rumsnamn(ax, rum_coords, rumsnamn, False,
                           bredd, djup, u_vec, n_vec)
        elif variant == 'V3':
            _rita_rum_skuggning(ax, rum_coords)
            _rita_rumsnamn(ax, rum_coords, rumsnamn, True,
                           bredd, djup, u_vec, n_vec)
        _rita_eldstad(ax, eld_pos, display_poly, bw, bh)
        ax.set_xlim(-bw * 0.1, bw * 1.1)
        ax.set_ylim(-bh * 0.1, bh * 1.1)
        ax.set_aspect('equal')
        ax.set_title('Planritning %s \u2014 %s (%s)\nskala 1:100'
                     % (variant, bet, kod), fontsize=10)
        ax.set_xlabel('meter', fontsize=8)
        ax.set_ylabel('meter', fontsize=8)
        fig.tight_layout()
        fig.savefig(path, dpi=150 if fmt == 'png' else None,
                    bbox_inches='tight')
        plt.close(fig)


def rita_ui_skiss(ut):
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.6), dpi=120)
    titles = [
        'A: Dra rektangel (tv\u00e5 h\u00f6rn)',
        'B: Ange bredd+djup och v\u00e4lj h\u00f6rn',
        'C: Bara rumsnamn (hela huset)',
    ]
    beskr = [
        '2 klick, fastnar mot\nytterv\u00e4ggarnas insida',
        '2 fingertryck + mobilval\n(h\u00f6rn 1-4)',
        '1 val, inget nytt\nhorn att placera',
    ]
    for i, ax in enumerate(axs):
        hus = [(0, 0), (10, 0), (10, 7), (0, 7), (0, 0)]
        xs = [p[0] for p in hus]
        ys = [p[1] for p in hus]
        ax.fill(xs, ys, color='#F5F5DC', alpha=0.9)
        ax.plot(xs, ys, color='#222', linewidth=2.2)
        inr = [(0.3, 0.3), (9.7, 0.3), (9.7, 6.7), (0.3, 6.7), (0.3, 0.3)]
        ax.plot([p[0] for p in inr], [p[1] for p in inr],
                color='#555', linewidth=1.0)
        if i == 0:
            ax.add_patch(mpatches.Rectangle((0.3, 0.3), 5.0, 4.0,
                                            fill=False, edgecolor='#000',
                                            linewidth=1.4))
            ax.plot(0.3, 0.3, 'o', color='#FF6B00', markersize=10)
            ax.plot(5.3, 4.3, 'o', color='#FF6B00', markersize=10)
            ax.text(5.3, 4.9, 'Klick 2', fontsize=8)
            ax.text(0.3, -0.5, 'Klick 1', fontsize=8)
            ax.text(2.8, 2.3, 'VARDAGSRUM', ha='center',
                    fontsize=9, fontweight='bold')
        elif i == 1:
            ax.add_patch(mpatches.Rectangle((0.3, 0.3), 5.0, 4.0,
                                            fill=False, edgecolor='#000',
                                            linewidth=1.4))
            ax.plot(0.3, 0.3, 's', color='#2244AA', markersize=11)
            ax.text(2.8, 2.3, 'VARDAGSRUM', ha='center',
                    fontsize=9, fontweight='bold')
            ax.text(2.8, 1.4, '5,0 \u00d7 4,0 m', ha='center',
                    fontsize=8, color='#333')
            ax.text(5.3, -0.6, 'H\u00f6rn: NV', fontsize=8)
        else:
            ax.fill([0.3, 9.7, 9.7, 0.3],
                    [0.3, 0.3, 6.7, 6.7],
                    color='#DDDDDD', alpha=0.5)
            ax.text(5, 3.5, 'HELA HUSET', ha='center',
                    fontsize=10, fontweight='bold')
        ax.plot(5, 2, 'o', color='#FF6B00', markersize=14)
        ax.text(5, 2, 'E', ha='center', va='center',
                fontsize=8, fontweight='bold', color='white')
        ax.set_xlim(-1, 11)
        ax.set_ylim(-1.2, 8)
        ax.set_aspect('equal')
        ax.set_title(titles[i], fontsize=10)
        ax.text(5, -1.0, beskr[i], ha='center', fontsize=8, color='#444')
        ax.axis('off')
    fig.suptitle('UI-skiss: tre s\u00e4tt att markera rummet (skiss, ej kod)',
                 fontsize=11)
    fig.tight_layout()
    out = os.path.join(ut, 'ui_skiss.png')
    fig.savefig(out, dpi=120, bbox_inches='tight')
    plt.close(fig)
    return out


def kor():
    rum = {
        '0117_MARGRETELUND_13_4': {'namn': 'VARDAGSRUM',
                                   'bredd': 5.0, 'djup': 4.0},
        '0160_LAHALL_12_9': {'namn': 'VARDAGSRUM',
                              'bredd': 4.5, 'djup': 3.5},
    }
    for f in FAST:
        poly = hamta_byggnad(f['kod'], f['trakt'], f['block'], f['enhet'],
                             f['fi_gpkg'], f['byggnad_gpkg'])
        bet = '%s %s:%s' % (f['trakt'], f['block'], f['enhet'])
        key = '%s_%s_%s_%s' % (f['kod'],
                                f['trakt'].replace('\u00c4', 'A'),
                                f['block'], f['enhet'])
        r = rum[key]
        for v in ('V1', 'V2', 'V3'):
            base = os.path.join(UTREDNING, '%s_%s' % (key, v))
            rita_variant(poly, f['kod'], bet, v, r['namn'],
                         r['bredd'], r['djup'],
                         base + '.png', base + '.pdf')
            print('Skrev', base + '.png', 'och', base + '.pdf')
    print('UI-skiss:', rita_ui_skiss(UTREDNING))


if __name__ == '__main__':
    kor()
