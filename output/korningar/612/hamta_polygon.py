# -*- coding: utf-8 -*-
'''Hamtar LAHALL 12:9 via /fastighet/search och plockar huvudbyggnad.'''
import json
import os
import sys
import urllib.request


def main():
    body = json.dumps({'kommun_kod': '0160', 'trakt': 'LAHALL',
                        'block': '12', 'enhet': '9'}).encode('utf-8')
    req = urllib.request.Request(
        'http://localhost:8000/fastighet/search', data=body,
        headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.loads(r.read().decode('utf-8'))
    on = [b for b in data['byggnader'] if b.get('on_property')]
    on.sort(key=lambda b: -b.get('area_kvm', 0))
    out = {
        'fastighet': {
            'trakt': data['trakt'], 'block': data['block'],
            'enhet': data['enhet'], 'area': data['area_kvm'],
            'center': data['center']},
        'huvudbyggnad': {
            'area_kvm': on[0]['area_kvm'],
            'coords_sweref': on[0]['coords_sweref'],
            'andamal': on[0].get('andamal', '')},
        'alla_on_property': [
            {'area_kvm': b['area_kvm'],
             'coords_sweref': b.get('coords_sweref'),
             'andamal': b.get('andamal', '')}
            for b in on],
    }
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      'lahall_poly.json')
    with open(ut, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=2)
    print('Huvudbyggnad area_kvm=', on[0]['area_kvm'])
    print('Hornpunkter:')
    for p in on[0]['coords_sweref']:
        print('  %.3f %.3f' % (p[0], p[1]))
    print('Fil:', ut)


if __name__ == '__main__':
    sys.exit(main())
