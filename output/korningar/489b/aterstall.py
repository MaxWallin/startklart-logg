#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 489: aterstallning om skriv_dop_489 --apply skulle gora fel.

Laser output/korningar/489b/fore.json och visar vad som behover rullas tillbaka
for att komma tillbaka till lage pre-489. Stodjer endast --dry-run i denna
omgang; --apply lamnas odefinierad tills Max sager till.
'''
import argparse
import json
import os
import sys

_ROT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, _ROT)
from startklart.db import query

FORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fore.json')


def las_fore():
    with open(FORE, encoding='utf-8') as fh:
        return json.load(fh)


def _efter():
    sql = (
        "SELECT id::text AS id, varumarke, modell, status, en_standard, kalla, typ, "
        " (SELECT array_agg(k ORDER BY k) FROM jsonb_object_keys(COALESCE(specs,'{}'::jsonb)) AS k) AS specs_keys "
        "FROM produkt "
        " WHERE typ LIKE %s OR varumarke = ANY(%s) "
        "ORDER BY varumarke, modell"
    )
    return query(sql, ('skor%', ['Premodul', 'Schiedel', 'NVI']))


def rapport():
    fore = las_fore()
    efter = _efter()
    fore_id = {r['id'] for r in fore}
    efter_id = {r['id'] for r in efter}
    nya = sorted(efter_id - fore_id)
    saknade = sorted(fore_id - efter_id)
    print('fore =', len(fore), 'rader; efter =', len(efter), 'rader')
    print('nya (skulle raderas vid aterstall) =', len(nya))
    for i in nya:
        for r in efter:
            if r['id'] == i:
                print('  DELETE', i, '|', r['varumarke'], '|', r['modell'])
    print('saknade (skulle aterinforas vid aterstall) =', len(saknade))
    for i in saknade:
        for r in fore:
            if r['id'] == i:
                print('  RESTORE', i, '|', r['varumarke'], '|', r['modell'])
    andrade = []
    fore_map = {r['id']: r for r in fore}
    for r in efter:
        f = fore_map.get(r['id'])
        if not f:
            continue
        diff = {}
        for key in ('status', 'en_standard', 'kalla', 'specs_keys'):
            if r[key] != f[key]:
                diff[key] = (f[key], r[key])
        if diff:
            andrade.append((r['id'], r['varumarke'], r['modell'], diff))
    print('andrade (skulle rullas tillbaka vid aterstall) =', len(andrade))
    for i, v, m, d in andrade:
        print('  UPDATE', i, '|', v, '|', m, '| diff =', d)


def _parse_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dry-run', action='store_true', default=True)
    return p.parse_args()


def main():
    _parse_args()
    rapport()
    print('aterstall.py: dry-run klar. --apply ej definierad an.')


if __name__ == '__main__':
    main()
