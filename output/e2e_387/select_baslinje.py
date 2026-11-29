# -*- coding: utf-8 -*-
'''IM baslinje: antal Contura med rokror_diameter_mm, Contura utan varde, Schiedel.'''
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from startklart.db import query


def main():
    rows = query(
        "SELECT COUNT(*) AS n FROM produkt"
        " WHERE varumarke = 'Contura' AND typ = 'eldstad'"
        " AND status = 'verifierad' AND NOT (specs ? 'dold')"
        " AND (specs ? 'rokror_diameter_mm')"
    )
    print('Contura med rokror_diameter_mm:', rows[0]['n'])

    rows = query(
        "SELECT modell, en_standard FROM produkt"
        " WHERE varumarke = 'Contura' AND typ = 'eldstad'"
        " AND status = 'verifierad' AND NOT (specs ? 'dold')"
        " AND NOT (specs ? 'rokror_diameter_mm')"
        " AND modell = 'i51'"
        " ORDER BY modell, en_standard LIMIT 2"
    )
    print('Contura i51 utan varde:')
    for r in rows:
        print(' ', r['modell'], '|', r['en_standard'])

    rows = query(
        "SELECT DISTINCT varumarke FROM produkt"
        " WHERE typ = 'eldstad' AND status = 'verifierad'"
        " AND NOT (specs ? 'dold')"
        " AND varumarke = 'Schiedel'"
    )
    print('Schiedel i varumarkeslistan (eldstad):', len(rows))

    rows = query(
        "SELECT modell FROM produkt"
        " WHERE varumarke = 'Schiedel' AND typ = 'eldstad'"
        " AND status = 'verifierad' AND NOT (specs ? 'dold')"
        " ORDER BY modell"
    )
    print('Schiedel modeller i eldstadsregistret:')
    for r in rows:
        print(' ', r['modell'])


if __name__ == '__main__':
    main()
