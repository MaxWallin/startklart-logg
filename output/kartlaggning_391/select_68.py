#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391: SELECT av de 68 Contura (verifierad eldstad) som varken ingick
i urval A eller B i session 384/385. Skriver CSV till stdout och fil.'''
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from startklart.db import query


SQL_68 = (
    "SELECT id::text AS id, modell, "
    " specs->>'en_standard' AS en_standard, "
    " specs->>'dop_nummer' AS dop_nummer, "
    " specs->>'stos_ytterdiameter_mm' AS stos_ytter, "
    " specs->>'rokror_diameter_mm' AS rokror, "
    " specs->>'flaggor' AS flaggor, "
    " specs->>'anslutning_alternativ' AS anslutning_alt, "
    " specs AS specs_json "
    "FROM produkt "
    "WHERE varumarke = 'Contura' AND typ='eldstad' AND status='verifierad' "
    " AND NOT (specs ? 'dold') "
    " AND NOT COALESCE( "
    "       ((COALESCE(specs->'flaggor','[]'::jsonb) @> '\"endast_ytterdiameter\"'::jsonb) "
    "        AND specs->>'rokror_diameter_mm' = '150') "
    "   OR  (NOT (specs ? 'rokror_diameter_mm') "
    "        AND specs->>'stos_ytterdiameter_mm' = '150'), FALSE) "
    "ORDER BY modell, specs->>'en_standard'"
)


AB_PATH = '/tmp/ab_ids.txt'


def main():
    with open(AB_PATH, encoding='utf-8') as f:
        ab_ids = {line.strip() for line in f if line.strip()}
    rows = query(SQL_68, ())
    rows = [r for r in rows if r['id'] not in ab_ids]
    outp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'select_68.csv')
    with open(outp, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['id', 'modell', 'en_standard', 'dop_nummer', 'stos_ytter', 'rokror', 'flaggor', 'anslutning_alt', 'specs_json'])
        for r in rows:
            w.writerow([
                r['id'], r['modell'], r['en_standard'], r['dop_nummer'],
                r['stos_ytter'], r['rokror'], r['flaggor'], r['anslutning_alt'],
                json.dumps(r['specs_json'], ensure_ascii=False, sort_keys=True),
            ])
    print('RADER:', len(rows))
    print('FIL:', outp)
    for r in rows:
        print('%s\t%s\t%s\t%s\tstos=%s\trokror=%s' % (
            r['id'], (r['modell'] or ''), (r['en_standard'] or ''),
            (r['dop_nummer'] or ''), r['stos_ytter'], r['rokror']))


if __name__ == '__main__':
    main()
