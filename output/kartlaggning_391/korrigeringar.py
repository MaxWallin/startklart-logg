#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391: korrigeringar pa stos_per_rad.json efter manuell granskning.
- Nollstalla 180 mm pa kakelugnar (mura-hal, ej stos).
- Satt i6 (CPR-220901) till 125 utv (samma som andra i6-raden) eftersom
  sitemap-matchningen for i6 slarvigt gav i61_plat_sten.pdf.
- i4 innerdiameter 126 mm -> invandigt.
'''
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

NOLLSTALL = [
    'a13e2518-ea98-403f-afb0-fa76cd5413cb',  # Duo 103
    '673d84df-8dd9-4028-974e-b45d9d1a11ed',  # Herrg\u00e5rd Classic 201
    'b79d53ba-20a0-4125-834b-2e923e779768',  # Rustik 101
    '3426096b-f6ef-4eee-a50f-64390d77b035',  # Safir Classic 205
]

I6_FIX = '81d5e2bc-a349-44bf-a7c9-00bbcf379607'
I6_KALLA = 'https://www.contura.eu/download/18.788720f1843c48d89d4d/1667465706869/iav_Contura_i6_SE.pdf'

I4_FIX = ['e5846042-804f-4e91-83ef-3f2ae797b3b6', '56c8dd86-c002-4f82-9e21-c6637d6c865e']


def main():
    with open(os.path.join(ROOT, 'stos_per_rad.json')) as f:
        rows = json.load(f)
    per_id = {r['id']: r for r in rows}
    for pid in NOLLSTALL:
        if pid in per_id:
            rec = per_id[pid]
            rec['stos_mm'] = None
            rec['invandigt_utvandigt'] = None
            rec['rader'].append('(180 mm var mura-halet enligt anvisning - ej stos; nollstalld)')
            rec['kallor'].append('korrigering: 180=hal')
    if I6_FIX in per_id:
        rec = per_id[I6_FIX]
        # overskriv det felaktiga i61-sitemap-matchet
        rec['stos_mm'] = 125
        rec['invandigt_utvandigt'] = 'utvandigt'
        rec['rader'].append('korrigerad: anvisning iav_Contura_i6_SE.pdf \u00b7 Anslutningsstosens ytterdiameter ar 125 mm')
        rec['kallor'].append('korrigering: samma anvisning som andra i6-raden')
    for pid in I4_FIX:
        if pid in per_id:
            rec = per_id[pid]
            if rec['stos_mm'] == 126 and rec['invandigt_utvandigt'] is None:
                rec['invandigt_utvandigt'] = 'invandigt'
    with open(os.path.join(ROOT, 'stos_per_rad.json'), 'w') as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    kanda = sum(1 for r in rows if r['stos_mm'])
    print('EFTER KORR: kanda=%d okanda=%d' % (kanda, 68 - kanda))


if __name__ == '__main__':
    main()
