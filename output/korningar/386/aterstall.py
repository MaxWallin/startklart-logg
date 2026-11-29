#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Aterstallning: skriver tillbaka specs ur fore.json for de 124 id:na (A + B).
Standard: --dry-run. Anvand --apply --bekrafta 124 for att skriva.
Las fore.json fran samma katalog som skriptet.'''
import argparse
import json
import os
import sys

_ROT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, _ROT)
from startklart.db import query, transaction

FORE_FIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fore.json')
VARUMARKE = 'Contura'
KALLA = 'Contura 2026-11-04'


def valda_ids(fore):
    ut = []
    for r in fore:
        specs = r['specs'] or {}
        if 'dold' in specs:
            continue
        flaggor = specs.get('flaggor') or []
        if 'endast_ytterdiameter' in flaggor and str(specs.get('rokror_diameter_mm')) == '150':
            ut.append(r['id'])
            continue
        if 'rokror_diameter_mm' not in specs and str(specs.get('stos_ytterdiameter_mm')) == '150':
            ut.append(r['id'])
    return ut


def _parse_args():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group()
    g.add_argument('--apply', action='store_true')
    g.add_argument('--dry-run', action='store_true', default=True)
    p.add_argument('--bekrafta', type=int, default=0)
    return p.parse_args()


def main():
    args = _parse_args()
    with open(FORE_FIL, 'r', encoding='utf-8') as f:
        fore = json.load(f)
    fore_map = {r['id']: r['specs'] for r in fore}
    ids = valda_ids(fore)
    print('aterstaller_antal=%d (forvantat 124)' % len(ids))
    if not args.apply:
        print('dry-run klar. inga db-andringar. (anvand --apply --bekrafta %d)' % len(ids))
        return
    if args.bekrafta != len(ids):
        print('FEL: --bekrafta %d men %d rader' % (args.bekrafta, len(ids)))
        sys.exit(1)
    skrivna = 0
    with transaction() as conn:
        with conn.cursor() as cur:
            for rid in ids:
                cur.execute(
                    'UPDATE produkt SET specs = %s::jsonb WHERE id = %s::uuid AND varumarke = %s',
                    (json.dumps(fore_map[rid]), rid, VARUMARKE),
                )
                if cur.rowcount != 1:
                    conn.rollback()
                    print('FEL: rowcount=%d pa %s' % (cur.rowcount, rid))
                    sys.exit(1)
                skrivna += 1
        conn.commit()
    print('skrivna=%d' % skrivna)


if __name__ == '__main__':
    main()
