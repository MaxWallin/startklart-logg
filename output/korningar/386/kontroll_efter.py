#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Kontroll efter skrivning: 124 Contura med ny data, ingen kvar med flagga,
   C-urval orort, stos orord, andra tillverkare orord.'''
import json
import os
import sys

_ROT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, _ROT)
from startklart.db import query


def main():
    fore_fil = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fore.json')
    with open(fore_fil, 'r', encoding='utf-8') as f:
        fore = json.load(f)
    fore_map = {r['id']: r for r in fore}

    r1 = query(
        "SELECT COUNT(*) AS c FROM produkt "
        "WHERE varumarke='Contura' AND typ='eldstad' AND status='verifierad' "
        " AND NOT (specs ? 'dold') "
        " AND specs->>'rokror_diameter_mm' = '150' "
        " AND specs->'kalla_falt'->>'rokror_diameter_mm' = 'Contura 2026-11-04'"
    )
    print('Contura med nytt varde + kalla: %d (forvantat 124)' % r1[0]['c'])

    r2 = query(
        "SELECT COUNT(*) AS c FROM produkt "
        "WHERE varumarke='Contura' AND typ='eldstad' AND status='verifierad' "
        " AND COALESCE(specs->'flaggor','[]'::jsonb) @> '\"endast_ytterdiameter\"'::jsonb"
    )
    print('Contura med flagga endast_ytterdiameter kvar: %d (forvantat 0)' % r2[0]['c'])

    r3 = query(
        "SELECT COUNT(*) AS c FROM produkt "
        "WHERE varumarke='Contura' AND typ='eldstad' AND status='verifierad' "
        " AND COALESCE(specs->'flaggor','[]'::jsonb) @> '\"flera_varden\"'::jsonb"
    )
    print('Contura med flera_varden kvar: %d' % r3[0]['c'])

    r4 = query(
        "SELECT varumarke, COUNT(*) FILTER (WHERE specs ? 'rokror_diameter_mm') AS n_rr, "
        " COUNT(*) AS total FROM produkt "
        "WHERE typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
        "GROUP BY varumarke ORDER BY varumarke"
    )
    print('Per tillverkare (n_rr/total):')
    for row in r4:
        print('  %s: %s/%s' % (row['varumarke'], row['n_rr'], row['total']))

    r5 = query(
        "SELECT id::text AS id, specs FROM produkt "
        "WHERE varumarke='Contura' AND typ='eldstad' AND status='verifierad' "
        " AND NOT (specs ? 'dold') "
        "ORDER BY id"
    )
    efter_map = {r['id']: r['specs'] for r in r5}
    nu_a_b_ids = set()
    for r in efter_map.values():
        pass
    r6 = query(
        "SELECT id::text AS id FROM produkt "
        "WHERE varumarke='Contura' AND typ='eldstad' AND status='verifierad' "
        " AND NOT (specs ? 'dold') "
        " AND specs->'kalla_falt'->>'rokror_diameter_mm' = 'Contura 2026-11-04'"
    )
    nu_a_b_ids = {r['id'] for r in r6}
    c_ids = set(fore_map.keys()) - nu_a_b_ids
    print('Antal C-id (orort forvantat): %d' % len(c_ids))
    diff_c = []
    for cid in c_ids:
        if fore_map[cid]['specs'] != efter_map.get(cid):
            diff_c.append(cid)
    print('C-id som skiljer sig mot fore.json: %d (forvantat 0)' % len(diff_c))
    if diff_c:
        for cid in diff_c[:5]:
            print('  diff %s' % cid)

    stos_diff = []
    for rid, fspecs in fore_map.items():
        f_s = fspecs['specs'].get('stos_ytterdiameter_mm')
        e_s = efter_map.get(rid, {}).get('stos_ytterdiameter_mm')
        if f_s != e_s:
            stos_diff.append((rid, f_s, e_s))
    print('Contura med andrad stos_ytterdiameter_mm: %d (forvantat 0)' % len(stos_diff))

    r7 = query(
        "SELECT COUNT(*) AS c FROM produkt "
        "WHERE varumarke<>'Contura' AND typ='eldstad' AND status='verifierad' "
        " AND specs->'kalla_falt'->>'rokror_diameter_mm' = 'Contura 2026-11-04'"
    )
    print('Icke-Contura med vart kalla-varde: %d (forvantat 0)' % r7[0]['c'])


if __name__ == '__main__':
    main()
