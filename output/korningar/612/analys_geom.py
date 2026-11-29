# -*- coding: utf-8 -*-
'''Analyserar LAHALL 12:9-polygonen: horn, vaggars utatnormal, OBB.'''
import json
import math
import os
import sys
sys.path.insert(0, '/Users/max/StartKlart')
from shapely.geometry import Point, Polygon
from startklart.generators.fasad_geometri import (
    byggnad_matt, wall_info, valj_vyer,
    _till_vaderstreck, _compass_bearing,
    skorsten_lage, narmaste_vagg)


def _bearing_to_vaderstreck_detalj(b):
    return '%.1f grader (%s)' % (b, _till_vaderstreck(b))


def _ut_normal(p0, p1, poly):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    mx = (p0[0] + p1[0]) / 2.0
    my = (p0[1] + p1[1]) / 2.0
    testpt = Point(mx + 0.01 * nx, my + 0.01 * ny)
    if poly.contains(testpt):
        nx, ny = -nx, -ny
    b = _compass_bearing(nx, ny)
    return (nx, ny), b, L


def main():
    fd = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'lahall_poly.json')
    with open(fd, 'r', encoding='utf-8') as f:
        data = json.load(f)
    hb = data['huvudbyggnad']
    pts = hb['coords_sweref']
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    poly = Polygon(pts)
    bl, bb, vinkel = byggnad_matt(poly)
    print('Huvudbyggnad area=%.1f kvm' % poly.area)
    print('OBB langd=%.2f m, bredd=%.2f m, vinkel=%.1f grader'
          % (bl, bb, vinkel))
    minx, miny, maxx, maxy = poly.bounds
    print('bounds min=(%.3f, %.3f) max=(%.3f, %.3f)'
          % (minx, miny, maxx, maxy))
    print()
    print('Horn (SWEREF, lokal mot bounds):')
    for i, p in enumerate(pts):
        print('  h%d world=(%.3f, %.3f) lokal=(%.3f, %.3f)'
              % (i, p[0], p[1], p[0] - minx, p[1] - miny))
    print()
    print('Yttervaggar (utatnormal mot vaderstreck):')
    for i in range(len(pts)):
        p0 = pts[i]
        p1 = pts[(i + 1) % len(pts)]
        (nx, ny), b, L = _ut_normal(p0, p1, poly)
        print('  k%d L=%.2f m normal=(%.3f, %.3f) azimut=%s'
              % (i, L, nx, ny, _bearing_to_vaderstreck_detalj(b)))
    print()
    walls = wall_info(poly)
    print('OBB-vaggar (fasad_geometri.wall_info):')
    for n, w in walls.items():
        nxy = w['normal']
        b = _compass_bearing(*nxy)
        print('  %s sida=%s normal=(%.3f, %.3f) %s flip=%s axis_m=%.2f'
              % (n, w['sida'], nxy[0], nxy[1],
                 _bearing_to_vaderstreck_detalj(b), w['flip'],
                 w['axis_m']))
    print()
    print('Sydostra hornet (max x, min y area):')
    pts_rank = sorted(range(len(pts)),
                       key=lambda i: (pts[i][0] - minx) - (pts[i][1] - miny),
                       reverse=True)
    for r, i in enumerate(pts_rank[:3]):
        print('  rank%d: h%d (%.3f, %.3f)' % (r, i, pts[i][0], pts[i][1]))
    so_i = pts_rank[0]
    print('Sydostligaste horn: h%d world=(%.3f, %.3f)'
          % (so_i, pts[so_i][0], pts[so_i][1]))
    print('Nordvastra hornet (min x, max y area):')
    pts_rank2 = sorted(range(len(pts)),
                        key=lambda i: (pts[i][1] - miny) - (pts[i][0] - minx),
                        reverse=True)
    for r, i in enumerate(pts_rank2[:3]):
        print('  rank%d: h%d (%.3f, %.3f)' % (r, i, pts[i][0], pts[i][1]))
    nv_i = pts_rank2[0]
    print('Nordvastligaste horn: h%d world=(%.3f, %.3f)'
          % (nv_i, pts[nv_i][0], pts[nv_i][1]))

    def _punkt_inat(i, avst):
        prev_p = pts[(i - 1) % len(pts)]
        next_p = pts[(i + 1) % len(pts)]
        p = pts[i]
        v1 = (prev_p[0] - p[0], prev_p[1] - p[1])
        v2 = (next_p[0] - p[0], next_p[1] - p[1])
        L1 = math.hypot(*v1)
        L2 = math.hypot(*v2)
        d = (v1[0] / L1 + v2[0] / L2, v1[1] / L1 + v2[1] / L2)
        Ld = math.hypot(*d)
        if Ld < 1e-9:
            return p
        d = (d[0] / Ld, d[1] / Ld)
        cand = (p[0] + avst * d[0], p[1] + avst * d[1])
        tries = 0
        while not poly.buffer(-0.01).contains(Point(cand)) and tries < 20:
            cand = (cand[0] + 0.1 * d[0], cand[1] + 0.1 * d[1])
            tries += 1
        return cand

    so_world = _punkt_inat(so_i, 0.8)
    nv_world = _punkt_inat(nv_i, 1.0)
    print()
    print('Eldstad SO (inne 0.5 m fran SO-horn):')
    print('  world=(%.3f, %.3f) lokal=(%.3f, %.3f)'
          % (so_world[0], so_world[1],
             so_world[0] - minx, so_world[1] - miny))
    inne_so = poly.buffer(1e-9).contains(Point(so_world))
    print('  inne i polygonen: %s' % inne_so)
    print('Genomforing NV (inne 0.8 m fran NV-horn):')
    print('  world=(%.3f, %.3f) lokal=(%.3f, %.3f)'
          % (nv_world[0], nv_world[1],
             nv_world[0] - minx, nv_world[1] - miny))
    inne_nv = poly.buffer(1e-9).contains(Point(nv_world))
    print('  inne i polygonen: %s' % inne_nv)
    print('Avstand mellan eldstad och genomforing (plan): %.2f m'
          % math.hypot(so_world[0] - nv_world[0],
                        so_world[1] - nv_world[1]))

    print()
    print('skorsten_lage (world -> OBB-lokal):')
    sxm_so, sym_so = skorsten_lage(poly, so_world)
    print('  SO world (%.3f, %.3f) -> OBB (%.2f, %.2f) narmaste=%s'
          % (so_world[0], so_world[1], sxm_so, sym_so,
             narmaste_vagg(poly, so_world)))
    sxm_nv, sym_nv = skorsten_lage(poly, nv_world)
    print('  NV world (%.3f, %.3f) -> OBB (%.2f, %.2f) narmaste=%s'
          % (nv_world[0], nv_world[1], sxm_nv, sym_nv,
             narmaste_vagg(poly, nv_world)))

    from startklart.generators.fasad_geometri import valj_vyer as _vv
    A, B, walls2 = _vv(poly, placement_m=so_world)
    print()
    print('valj_vyer med eldstad i SO: A=%s(%s) B=%s(%s)'
          % (A, walls2[A]['vaderstreck'], B, walls2[B]['vaderstreck']))
    A2, B2, _ = _vv(poly, placement_m=nv_world)
    print('valj_vyer med eldstad i NV: A=%s(%s) B=%s(%s)'
          % (A2, walls2[A2]['vaderstreck'], B2, walls2[B2]['vaderstreck']))

    out = {'so_world': list(so_world), 'nv_world': list(nv_world),
            'so_lokal': [so_world[0] - minx, so_world[1] - miny],
            'nv_lokal': [nv_world[0] - minx, nv_world[1] - miny],
            'bounds': [minx, miny, maxx, maxy],
            'obb_langd': bl, 'obb_bredd': bb, 'obb_vinkel': vinkel}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            'punkter.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=2)


if __name__ == '__main__':
    sys.exit(main())
