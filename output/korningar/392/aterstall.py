#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Aterstallning av session 392: tar bort rokror_diameter_mm och motsvarande kalla
for de 37 id i g1_klar_ids.txt. Enbart --dry-run (ingen skrivning).'''
import argparse
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.dirname(os.path.dirname(os.path.dirname(HAR)))
sys.path.insert(0, ROT)

from startklart.db import query

KALLA = 'Contura 2026-11-04 (stos enligt anvisning)'
IDS37 = os.path.join(ROT, 'output', 'kartlaggning_391', 'g1_klar_ids.txt')

SQL = (
    "SELECT id::text AS id, modell, "
    " specs->>'rokror_diameter_mm' AS diam, "
    " specs->'kalla_falt'->>'rokror_diameter_mm' AS kalla "
    "FROM produkt "
    "WHERE id = ANY(%s::uuid[]) AND varumarke = 'Contura' "
    " AND specs->>'rokror_diameter_mm' = '150' "
    " AND specs->'kalla_falt'->>'rokror_diameter_mm' = %s "
    "ORDER BY modell, en_standard"
)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dry-run', action='store_true', default=True)
    ap.parse_args()
    with open(IDS37) as f:
        ids = [x.strip() for x in f if x.strip()]
    rows = query(SQL, (ids, KALLA))
    print('=== ATERSTALLNING (dry-run) %d rader ===' % len(rows))
    for r in rows:
        print('  %s | %s | diam=%s | kalla=%s' % (r['id'], r['modell'], r['diam'], r['kalla']))
    print('SUMMA =', len(rows))


if __name__ == '__main__':
    main()
