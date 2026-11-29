#!/usr/bin/env python3
'''Session 484 fore-bilder: visar BUG-state (lang_b som fasad A fast
skorstenen ligger pa ostra sidan). Spar fasad fore for SE-hornet
(placement som utloste buggen i produktion).'''
import os
import json
import requests


BAS = 'http://127.0.0.1:8000'
UT = os.path.dirname(os.path.abspath(__file__))
HEMLIGT = os.path.abspath(
    os.path.join(UT, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt'))


def session():
    s = requests.Session()
    with open(HEMLIGT, 'r', encoding='utf-8') as f:
        s.post(BAS + '/api/pilot/kod', json={'kod': f.read().strip()},
               timeout=30)
    return s


def main():
    s = session()
    r = s.post(BAS + '/fastighet/search',
                json={'trakt': 'LAH\u00c4LL', 'block': '12',
                      'enhet': '9', 'kommun_kod': '0160'}, timeout=120)
    fast = r.json()
    on = [b for b in fast['byggnader'] if b.get('on_property')]
    on.sort(key=lambda b: -b.get('area_kvm', 0))
    sw = on[0]['coords_sweref']
    pts = [[c[0], c[1]] for c in sw]
    # SE-hornet (8.0, 2.5 local) utloste buggen i gamla koden.
    fd = {
        'kommun_kod': '0160',
        'beteckning': 'LAH\u00c4LL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(pts),
        'placement_x': '8.0',
        'placement_y': '2.5',
        'takform': 'sadeltak',
        'vagghojd_m': '2.7',
        'taklutning_grader': '27',
        'skorsten_over_nock_m': '1.0',
    }
    r = s.post(BAS + '/api/eldstad/fasad_forhandsvisning',
                data=fd, timeout=60)
    b = r.json()
    meta = b.get('meta', {})
    print('BUG: SE-hornet local=(8.0, 2.5)')
    print(json.dumps({k: v for k, v in meta.items() if k in (
        'vy_langsida_vagg', 'vy_gavel_vagg',
        'fasad_vaderstreck_langsida', 'fasad_vaderstreck_gavel',
        'skorsten_x_m', 'skorsten_y_m',
    )}, indent=2, ensure_ascii=False))
    import base64
    png = base64.b64decode(b['png_base64'])
    out = os.path.join(UT, 'fore_fasad.png')
    with open(out, 'wb') as fh:
        fh.write(png)
    print('sparat:', out)


if __name__ == '__main__':
    main()
