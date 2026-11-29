#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Kontroller efter session 388.'''
import json
import os
import sys

_ROT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, _ROT)
from startklart.db import query

KALLA = 'Contura 2026-11-04'


def _specs_diff(a, b):
    out = {}
    for k in set(a.keys()) | set(b.keys()):
        if a.get(k) != b.get(k):
            out[k] = (a.get(k), b.get(k))
    return out


def main():
    rader = query(
        "SELECT id::text AS id, modell, specs FROM produkt "
        "WHERE varumarke='Contura' AND typ='eldstad' AND status='verifierad' "
        " AND NOT (specs ? 'dold') "
        "ORDER BY id"
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fore.json'), 'r', encoding='utf-8') as f:
        fore = {r['id']: r for r in json.load(f)}

    med_kalla_flagga_kvar = 0
    med_flagga_totalt = []
    annat_falt_andrat_antal = 0
    annat_falt_andrat_exempel = []

    for r in rader:
        specs = r['specs'] or {}
        flaggor = specs.get('flaggor') or []
        kf = specs.get('kalla_falt') or {}
        har_kalla = kf.get('rokror_diameter_mm') == KALLA
        har_flagga = 'endast_ytterdiameter' in flaggor

        if har_kalla and har_flagga:
            med_kalla_flagga_kvar += 1

        if har_flagga:
            med_flagga_totalt.append({
                'id': r['id'],
                'modell': r['modell'],
                'rokror_diameter_mm': specs.get('rokror_diameter_mm'),
                'kalla_rokror': kf.get('rokror_diameter_mm'),
            })

        fs = fore.get(r['id'], {}).get('specs') or {}
        fs_jam = dict(fs)
        s_jam = dict(specs)
        fs_jam.pop('flaggor', None)
        s_jam.pop('flaggor', None)
        d = _specs_diff(fs_jam, s_jam)
        if d:
            annat_falt_andrat_antal += 1
            if len(annat_falt_andrat_exempel) < 3:
                annat_falt_andrat_exempel.append({'id': r['id'], 'modell': r['modell'], 'diff': d})

    print('Contura med kalla=%s som har endast_ytterdiameter kvar: %d (forvantat 0)' % (KALLA, med_kalla_flagga_kvar))
    print('Contura med endast_ytterdiameter totalt: %d' % len(med_flagga_totalt))
    for x in med_flagga_totalt:
        print('  %s | %s | rokror=%s | kalla=%s' % (x['id'], x['modell'], x['rokror_diameter_mm'], x['kalla_rokror']))
    print('Contura med andrat falt utanfor flaggor: %d (forvantat 0)' % annat_falt_andrat_antal)
    for x in annat_falt_andrat_exempel:
        print('  %s | %s | diff: %s' % (x['id'], x['modell'], x['diff']))


if __name__ == '__main__':
    main()
