#!/usr/bin/env python3
'''Verifierar att SE-hornet (som var brutet fore fixet) nu picker
lang_a (oster) som fasad A.'''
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

    for namn, pl in (('se_hornet', (8.0, 2.5)),
                      ('nv_hornet', (3.0, 11.0))):
        fd = {
            'kommun_kod': '0160',
            'beteckning': 'LAH\u00c4LL 12:9',
            'rokkanal_typ': 'invandig',
            'polygon_json': json.dumps(pts),
            'placement_x': str(pl[0]),
            'placement_y': str(pl[1]),
            'takform': 'sadeltak',
            'vagghojd_m': '2.7',
            'taklutning_grader': '27',
            'skorsten_over_nock_m': '1.0',
        }
        r = s.post(BAS + '/api/eldstad/fasad_forhandsvisning',
                    data=fd, timeout=60)
        b = r.json()
        meta = b.get('meta', {})
        print('%s: A=%s(%s) B=%s(%s) x_lang=%s x_gav=%s' % (
            namn,
            meta.get('vy_langsida_vagg'), meta.get('fasad_vaderstreck_langsida'),
            meta.get('vy_gavel_vagg'), meta.get('fasad_vaderstreck_gavel'),
            meta.get('skorsten_x_m_i_langsida_vy'),
            meta.get('skorsten_x_m_i_gavel_vy')))


if __name__ == '__main__':
    main()
