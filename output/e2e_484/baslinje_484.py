#!/usr/bin/env python3
'''Session 484 baslinje: LAHALL 12:9 (0160) med eldstad vid ostra resp.
vastra ytterväggen. Visar var skorstenen ritas och loggar meta.'''
import os
import json
import requests


BAS = 'http://127.0.0.1:8000'
UT = os.path.dirname(os.path.abspath(__file__))
HEMLIGT = os.path.abspath(
    os.path.join(UT, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt'))


def las_kod():
    with open(HEMLIGT, 'r', encoding='utf-8') as f:
        return f.read().strip()


def session():
    s = requests.Session()
    k = las_kod()
    r = s.post(BAS + '/api/pilot/kod', json={'kod': k}, timeout=30)
    r.raise_for_status()
    return s


def hamta(s):
    r = s.post(BAS + '/fastighet/search',
                json={'trakt': 'LAH\u00c4LL', 'block': '12',
                      'enhet': '9', 'kommun_kod': '0160'},
                timeout=120)
    r.raise_for_status()
    return r.json()


def pick_byggnad(fast):
    on = [b for b in (fast.get('byggnader') or []) if b.get('on_property')]
    on.sort(key=lambda b: -b.get('area_kvm', 0))
    return on[0]


def main():
    s = session()
    fast = hamta(s)
    bygg = pick_byggnad(fast)
    sw = bygg['coords_sweref']
    minx = min(c[0] for c in sw)
    miny = min(c[1] for c in sw)
    local = [[c[0] - minx, c[1] - miny] for c in sw]
    bw = max(c[0] for c in local)
    bh = max(c[1] for c in local)
    print('byggnad area=%.1f, bw=%.2f, bh=%.2f' % (
        bygg.get('area_kvm', 0.0), bw, bh))
    print('sweref bounds: min=(%.2f,%.2f) max=(%.2f,%.2f)' % (
        minx, miny, minx + bw, miny + bh))
    pts = [[c[0], c[1]] for c in sw]

    # polygon lutar; realistisk placering nara ostra/vastra ytterväggen
    # (inomhus, snappad till ca 0,6 m fran ytterväggen)
    for namn, placement in (
        ('oster', (7.3, 6.84)),
        ('vaster', (2.0, 6.84)),
    ):
        fd = {
            'kommun_kod': '0160',
            'beteckning': 'LAH\u00c4LL 12:9',
            'rokkanal_typ': 'invandig',
            'polygon_json': json.dumps(pts),
            'placement_x': str(placement[0]),
            'placement_y': str(placement[1]),
            'takform': 'sadeltak',
            'vagghojd_m': '2.7',
            'taklutning_grader': '27',
            'skorsten_over_nock_m': '1.0',
        }
        r = s.post(BAS + '/api/eldstad/fasad_forhandsvisning',
                    data=fd, timeout=60)
        print('\n=== %s placering world=(%.2f, %.2f) ===' % (
            namn, minx + placement[0], miny + placement[1]))
        if r.status_code != 200:
            print('FEL status=%s body=%s' % (r.status_code, r.text[:400]))
            continue
        b = r.json()
        meta = b.get('meta', {})
        print(json.dumps({k: v for k, v in meta.items() if k in (
            'vy_langsida_vagg', 'vy_gavel_vagg',
            'fasad_vaderstreck_langsida', 'fasad_vaderstreck_gavel',
            'vy_langsida_flip', 'vy_gavel_flip',
            'skorsten_x_m', 'skorsten_y_m',
            'skorsten_x_m_i_langsida_vy', 'skorsten_x_m_i_gavel_vy',
            'langsida_mm', 'gavel_mm',
        )}, indent=2, ensure_ascii=False))
        import base64
        png = base64.b64decode(b['png_base64'])
        out = os.path.join(UT, 'fore_fasad_' + namn + '.png')
        with open(out, 'wb') as fh:
            fh.write(png)
        print('sparat: %s (%d B)' % (out, len(png)))


if __name__ == '__main__':
    main()
