from __future__ import annotations
import os
import sys
sys.path.insert(0, os.getcwd())
from startklart import config as _cfg  # noqa: F401
from startklart.db import query as q


SQL_A = (
    "SELECT id, modell, en_standard, "
    " specs->>'rokror_diameter_mm' AS diam, "
    " specs->>'stos_ytterdiameter_mm' AS stos, "
    " COALESCE(specs->'flaggor','[]'::jsonb) AS flaggor, "
    " specs->'kalla_falt'->>'rokror_diameter_mm' AS kalla "
    "FROM produkt "
    "WHERE varumarke = 'Contura' "
    " AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
    " AND (COALESCE(specs->'flaggor','[]'::jsonb) @> '\"endast_ytterdiameter\"'::jsonb) "
    " AND specs->>'rokror_diameter_mm' = '150' "
    "ORDER BY modell, en_standard"
)

SQL_B = (
    "SELECT id, modell, en_standard, "
    " specs->>'rokror_diameter_mm' AS diam, "
    " specs->>'stos_ytterdiameter_mm' AS stos, "
    " COALESCE(specs->'flaggor','[]'::jsonb) AS flaggor, "
    " specs->'kalla_falt'->>'rokror_diameter_mm' AS kalla "
    "FROM produkt "
    "WHERE varumarke = 'Contura' "
    " AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
    " AND NOT (specs ? 'rokror_diameter_mm') "
    " AND specs->>'stos_ytterdiameter_mm' = '150' "
    "ORDER BY modell, en_standard"
)

SQL_C = (
    "SELECT id, modell, en_standard, "
    " specs->>'rokror_diameter_mm' AS diam, "
    " specs->>'stos_ytterdiameter_mm' AS stos, "
    " COALESCE(specs->'flaggor','[]'::jsonb) AS flaggor, "
    " specs->'kalla_falt'->>'rokror_diameter_mm' AS kalla "
    "FROM produkt "
    "WHERE varumarke = 'Contura' "
    " AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
    " AND NOT COALESCE( "
    "       ((COALESCE(specs->'flaggor','[]'::jsonb) @> '\"endast_ytterdiameter\"'::jsonb) "
    "        AND specs->>'rokror_diameter_mm' = '150') "
    "   OR  (NOT (specs ? 'rokror_diameter_mm') "
    "        AND specs->>'stos_ytterdiameter_mm' = '150'), FALSE) "
    "ORDER BY modell, en_standard"
)

SQL_STOS_ANNAT = (
    "SELECT id, modell, en_standard, "
    " specs->>'rokror_diameter_mm' AS diam, "
    " specs->>'stos_ytterdiameter_mm' AS stos "
    "FROM produkt "
    "WHERE varumarke = 'Contura' "
    " AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold') "
    " AND specs ? 'stos_ytterdiameter_mm' "
    " AND specs->>'stos_ytterdiameter_mm' <> '150' "
    "ORDER BY modell, en_standard"
)


def _dump(sql, rubrik):
    print('===', rubrik, '===')
    print('SQL:', sql)
    rows = q(sql)
    print('antal:', len(rows))
    for r in rows:
        flaggor = r.get('flaggor') if hasattr(r, 'get') else (r['flaggor'] if 'flaggor' in r else None)
        kalla = r.get('kalla') if hasattr(r, 'get') else (r['kalla'] if 'kalla' in r else None)
        print(
            r['modell'], '|', r['id'], '|', r['en_standard'], '|',
            'diam=', r['diam'], '| stos=', r['stos'], '|',
            'flaggor=', str(flaggor), '|', 'kalla=', kalla,
        )
    print()
    return len(rows)


def main():
    a = _dump(SQL_A, 'URVAL A (flagga endast_ytterdiameter och rokror_diameter_mm=150)')
    b = _dump(SQL_B, 'URVAL B (rokror_diameter_mm saknas och stos_ytterdiameter_mm=150)')
    c = _dump(SQL_C, 'URVAL C (ovrigt: rokror saknas och stos annat an 150 eller saknas)')
    print('SUMMA A+B+C =', a + b + c)
    print()
    _dump(SQL_STOS_ANNAT, 'Contura-modeller med annat stosmatt an 150')


if __name__ == '__main__':
    main()
