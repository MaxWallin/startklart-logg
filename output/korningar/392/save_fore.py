#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Sparar specs for alla 192 verifierade Contura till fore.json (jamforelse efterat).'''
import json
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.dirname(os.path.dirname(os.path.dirname(HAR)))
sys.path.insert(0, ROT)

from startklart.db import query

SQL = (
    "SELECT id::text AS id, modell, en_standard, "
    " specs::text AS specs_text "
    "FROM produkt "
    "WHERE varumarke = 'Contura' AND typ='eldstad' AND status='verifierad' "
    " AND NOT (specs ? 'dold') "
    "ORDER BY modell, en_standard"
)


def main():
    rows = query(SQL)
    ut = []
    for r in rows:
        specs = json.loads(r['specs_text']) if r['specs_text'] else {}
        ut.append({'id': r['id'], 'modell': r['modell'], 'en_standard': r['en_standard'], 'specs': specs})
    path = os.path.join(HAR, 'fore.json')
    with open(path, 'w') as f:
        json.dump(ut, f, ensure_ascii=False, indent=2)
    print('sparat %d rader till %s' % (len(ut), path))


if __name__ == '__main__':
    main()
