# 632b - Tak-undantag for e2e-pilotkoden

## AXZ - undantag
Status: OK

`startklart/skydd/tak.py`: ny `_undantagna()` laser `TAK_UNDANTAG` ur env vid varje anrop; `rakna_generering` och `rakna_kommun` returnerar `False` direkt om `str(pid)` finns i listan.

Nytt skript `scripts/pilotkod_id.py` laser `lokal_hemligt/pilotkod_e2e.txt` (visas aldrig), slar upp id via `pilotkod_store.kod_finns_aktiv` (Neon SELECT efter `vack_neon.py`), skriver bara id, exit 2 vid saknas.

Korning:
```
$ bash scripts/k.sh python3 scripts/vack_neon.py
NEON VAKEN 1.7
$ bash scripts/k.sh python3 scripts/pilotkod_id.py
0c2801b2-722a-4c31-a260-e78e076e9a23
```

Nyckelord: TAK_UNDANTAG

## AYA - prova
Status: OK

Ny fil `tests/test_skydd_632b.py` (3 testfall): (1) id i TAK_UNDANTAG tal 100 genereringar och 20 kommuner utan 429; (2) annat id far 429 pa 41:a; (3) TAK_UNDANTAG tom beter sig som 632.

Korning:
```
$ bash scripts/k.sh python3 -m pytest tests/test_skydd_632b.py tests/test_skydd_632.py tests/test_skydd_631.py -q
.................                                                        [100%]
17 passed, 1 warning in 7.70s
```

HELA SVITEN KORS INTE.

Nyckelord: passed

## AYB - avslut
Status: OK

Commit `Skydd 632b: tak-undantag for e2e` pa main; push till origin main gick igenom. E2E-id fran AXZ.3: `0c2801b2-722a-4c31-a260-e78e076e9a23`.

```
$ bash scripts/k.sh git log -1 --format=%H main
862e5496470122e870e4ff24c0de3285e5dfeef5
$ bash scripts/k.sh git log -1 --format=%H origin/main
862e5496470122e870e4ff24c0de3285e5dfeef5
$ bash scripts/k.sh git branch --show-current
main
```

Nyckelord: SAMLAT

## Forslag
- Satt `TAK_UNDANTAG=0c2801b2-722a-4c31-a260-e78e076e9a23` i `/opt/startklart-secrets/mejl.env` pa VPS innan deploy av 631+632, sa deployens `e2e_prod`-check (>40 genereringar) inte stoppas av tak. VPS ej kontrollerad i denna session.
- Dokumentera `TAK_UNDANTAG` i `docs/ref/` eller STATUS.md nar 631+632 deployas.

---
HEAD main: `862e5496470122e870e4ff24c0de3285e5dfeef5`
origin/main: `862e5496470122e870e4ff24c0de3285e5dfeef5`
git branch --show-current: `main`
VPS ej kontrollerad.

SAMLAT
