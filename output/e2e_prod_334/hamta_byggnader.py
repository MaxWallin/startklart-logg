#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Hamtar byggnader for 0160 LAHALL 12:9 och 0117 MARGRETELUND 13:4 via
POST /api/fastighet/search; skriver dimensioner som kan anvandas som
placement_x/y (meter fran byggnadens SW-horn).'''
import json
import os
import sys

import requests

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))


def _sess():
    s = requests.Session()
    with open(os.path.join(ROT, 'lokal_hemligt', 'pilotkod_e2e.txt')) as f:
        kod = f.read().strip()
    s.post('https://startklart.ai/api/pilot/kod',
           json={'kod': kod}, timeout=15).raise_for_status()
    return s


def _hamta(sess, kommun, trakt, block, enhet):
    r = sess.post(
        'https://startklart.ai/fastighet/search',
        json={'kommun_kod': kommun, 'trakt': trakt,
              'block': block, 'enhet': enhet},
        timeout=120,
    )
    r.raise_for_status()
    j = r.json()
    print('--', kommun, trakt, block, enhet)
    print('   antal byggnader_on_property:', j.get('byggnader_on_property'))
    for b in j.get('byggnader', []):
        if not b.get('on_property'):
            continue
        cs = b.get('coords_sweref') or []
        if not cs:
            continue
        xs = [c[0] for c in cs]
        ys = [c[1] for c in cs]
        print('   on_property polygon: area=%s, bredd_m=%.1f, hojd_m=%.1f'
              % (b.get('area_kvm'), max(xs) - min(xs), max(ys) - min(ys)))
        print('   bounds_sweref min=(%.1f, %.1f) max=(%.1f, %.1f)'
              % (min(xs), min(ys), max(xs), max(ys)))
    # Spara allt till fil
    utfil = os.path.join(HAR, 'byggnad_%s.json' % kommun)
    with open(utfil, 'w', encoding='utf-8') as f:
        json.dump(j, f, ensure_ascii=False)
    print('   skrev', utfil)


def main():
    sess = _sess()
    _hamta(sess, '0160', 'LAH\u00c4LL', '12', '9')
    _hamta(sess, '0117', 'MARGRETELUND', '13', '4')


if __name__ == '__main__':
    main()
