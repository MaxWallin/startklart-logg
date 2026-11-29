#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Dumpa alla verifierade Contura (id, specs) till fore.json for aterstallning.'''
import json
import os
import sys

_ROT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, _ROT)
from startklart.db import query

SQL = (
    "SELECT id::text AS id, modell, en_standard, specs "
    "FROM produkt "
    "WHERE varumarke = 'Contura' AND typ='eldstad' AND status='verifierad' "
    " AND NOT (specs ? 'dold') "
    "ORDER BY id"
)


def main():
    rader = query(SQL)
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fore.json')
    with open(ut, 'w', encoding='utf-8') as f:
        json.dump(rader, f, ensure_ascii=False, indent=2, default=str)
    print('dumpat=%d till %s' % (len(rader), ut))


if __name__ == '__main__':
    main()
