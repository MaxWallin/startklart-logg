from __future__ import annotations
import os, sys
sys.path.insert(0, os.getcwd())
from startklart import config as _cfg  # noqa: F401
from startklart.db import query as q


def main():
    print('=== per tillverkare: antal verifierade eldstader + med/utan diameter/flagga ===')
    rows = q(
        "SELECT varumarke, "
        " COUNT(*) FILTER (WHERE (specs ? 'rokror_diameter_mm') OR NOT (specs ? 'rokror_diameter_mm')) AS totalt, "
        " COUNT(*) FILTER (WHERE (specs ? 'rokror_diameter_mm') AND NOT (COALESCE(specs->'flaggor','[]'::jsonb) @> '\"endast_ytterdiameter\"'::jsonb)) AS riktig, "
        " COUNT(*) FILTER (WHERE (specs ? 'rokror_diameter_mm') AND (COALESCE(specs->'flaggor','[]'::jsonb) @> '\"endast_ytterdiameter\"'::jsonb)) AS endast_ytter, "
        " COUNT(*) FILTER (WHERE NOT (specs ? 'rokror_diameter_mm')) AS utan "
        "FROM produkt "
        "WHERE typ = 'eldstad' AND status = 'verifierad' AND NOT (specs ? 'dold') "
        "GROUP BY varumarke ORDER BY varumarke"
    )
    for r in rows:
        print(r['varumarke'], r['totalt'], r['riktig'], r['endast_ytter'], r['utan'])

    print()
    print('=== Contura: modell | stos | flagga | kalla_falt ===')
    rows = q(
        "SELECT modell, en_standard, "
        " specs->>'rokror_diameter_mm' AS diam, "
        " specs->>'stos_ytterdiameter_mm' AS stos, "
        " COALESCE(specs->'flaggor','[]'::jsonb) AS flaggor, "
        " specs->'kalla_falt'->>'rokror_diameter_mm' AS kalla "
        "FROM produkt "
        "WHERE varumarke ILIKE 'Contura' "
        " AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
        "ORDER BY modell, en_standard"
    )
    for r in rows:
        print(r['modell'], '|', r['en_standard'], '|', r['diam'], '|', r['stos'], '|', str(r['flaggor']), '|', r['kalla'])

    print()
    print('=== Jotul: saknar varde ===')
    rows = q(
        "SELECT modell, en_standard, "
        " specs->>'rokror_diameter_mm' AS diam, "
        " specs->>'stos_ytterdiameter_mm' AS stos "
        "FROM produkt "
        "WHERE (varumarke ILIKE 'J\u00f8tul' OR varumarke ILIKE 'Jotul') "
        " AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
        " AND NOT (specs ? 'rokror_diameter_mm') "
        "ORDER BY modell, en_standard"
    )
    for r in rows:
        print(r['modell'], '|', r['en_standard'], '|', 'diam=', r['diam'], 'stos=', r['stos'])

    print()
    print('=== Alla tillverkare utom Contura och Jotul: saknar varde ===')
    rows = q(
        "SELECT varumarke, modell, en_standard, "
        " specs->>'stos_ytterdiameter_mm' AS stos "
        "FROM produkt "
        "WHERE typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
        " AND NOT (specs ? 'rokror_diameter_mm') "
        " AND varumarke NOT ILIKE 'Contura' "
        " AND varumarke NOT ILIKE 'J\u00f8tul' AND varumarke NOT ILIKE 'Jotul' "
        "ORDER BY varumarke, modell"
    )
    for r in rows:
        print(r['varumarke'], '|', r['modell'], '|', r['en_standard'], '| stos=', r['stos'])


if __name__ == '__main__':
    main()
