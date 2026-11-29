#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Kontroll efter session 392-skrivningen: ska ge 124+37=161 raknat per kalla,
samt diff per id mot fore.json = 0 for de 31 ovriga.'''
import json
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.dirname(os.path.dirname(os.path.dirname(HAR)))
sys.path.insert(0, ROT)

from startklart.db import query

SQL_PER_KALLA = (
    "SELECT COALESCE(specs->'kalla_falt'->>'rokror_diameter_mm','(ingen)') AS kalla, "
    " COUNT(*) AS n "
    "FROM produkt "
    "WHERE varumarke = 'Contura' AND typ='eldstad' AND status='verifierad' "
    " AND NOT (specs ? 'dold') AND (specs ? 'rokror_diameter_mm') "
    "GROUP BY 1 ORDER BY 1"
)

SQL_ALLA = (
    "SELECT id::text AS id, specs::text AS specs_text "
    "FROM produkt "
    "WHERE varumarke = 'Contura' AND typ='eldstad' AND status='verifierad' "
    " AND NOT (specs ? 'dold') "
    "ORDER BY id"
)

IDS37 = os.path.join(ROT, 'output', 'kartlaggning_391', 'g1_klar_ids.txt')


def main():
    for r in query(SQL_PER_KALLA):
        print('KALLA %s: %d' % (r['kalla'], r['n']))
    rows = query(SQL_ALLA)
    with open(os.path.join(HAR, 'fore.json')) as f:
        fore = {r['id']: r['specs'] for r in json.load(f)}
    with open(IDS37) as f:
        andrade = set(line.strip() for line in f if line.strip())
    diff = 0
    for r in rows:
        if r['id'] in andrade:
            continue
        specs = json.loads(r['specs_text']) if r['specs_text'] else {}
        if specs != fore.get(r['id']):
            diff += 1
            print('DIFF id=%s' % r['id'])
    print('ovriga oforandrade: diff=%d (forvantat 0 av %d)' % (diff, len(rows) - len(andrade)))


if __name__ == '__main__':
    main()
