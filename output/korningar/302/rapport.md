# AVSLUTSRAPPORT Session 302

## XO — baslinje

```
Already on 'main'
Already up to date.
HEAD: 1f1eb7fe541c8a7c6cf52330a570a342c17137f2
origin/main: 1f1eb7fe541c8a7c6cf52330a570a342c17137f2
BASLINJE anvander HEAD 1f1eb7fe541c8a7c6cf52330a570a342c17137f2
BASLINJE OK
output/ko/301/KLAR finns.
```

Grep i `startklart/pilotkod_store.py`:
```
29:def normalisera(kod):
54:def admin_cookie_varde_fran_kod(kod_norm):
55:    sha = hashlib.sha256(kod_norm.encode('utf-8')).hexdigest()
```

Nyckelord: BASLINJE.

Status: OK

## XP — hashen och verktyget

Krav 1 — `startklart/config/pilotadmin.json` for `id=max`:
```
"sha256": "665c4cf28c0aed9138d08ed9d5a656a2eca5c2ff74db34f8cb92d4c58eebbf24"
```

Krav 2 — `scripts/pilotkod.py admin-hash`:
```
$ echo 'AB-12 cd' | python3 scripts/pilotkod.py admin-hash
02a781a698d64ddb428878d7eb69b80e63d6b065d8a5961012d43f55b154c5fa
$ echo 'ab12cd' | python3 scripts/pilotkod.py admin-hash
02a781a698d64ddb428878d7eb69b80e63d6b065d8a5961012d43f55b154c5fa
```

Krav 3 — ingen annan andring av pilotsparren (bara `pilotadmin.json`-hashen for `id=max`, `scripts/pilotkod.py` +17 rader, `docs/ref/frontend.md` +4 rader).

Nyckelord: pilotadmin.

Status: OK

## XQ — tester och avslut

Nya tester:
```
$ python3 -m pytest tests/test_adminkod_hash_302.py -q
6 passed, 1 warning in 4.36s
```

Hela sviten (nohup + disown + sleep 500 x 5 + tail):
```
2778 passed, 5 skipped, 57 warnings in 2476.19s (0:41:16)
```

Docs:
```
$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.12s
STATUS.md: 19141 bytes (< 20000)
```

Commit och push:
```
[main 939882d] feat(session302): adminkodens hash gors pa normaliserad kod
 5 files changed, 151 insertions(+), 7 deletions(-)
 create mode 100644 tests/test_adminkod_hash_302.py
To https://github.com/MaxWallin/StartKlart.git
   1f1eb7f..939882d  main -> main
```

Server stoppad; `scripts/spegla_docs.py`: `Speglat 36 filer till /Users/max/StartKlart/output/docs`.

Granska:
```
$ python3 scripts/granska.py --session 302 --bas 1f1eb7f
SKREV /Users/max/StartKlart/output/granskning/302.md
```

Fallna kommandon (ur `output/granskning/302.md`):
- 2026-10-27T21:47:44Z  exit=1  cmd: lsof -i :8000  (exit 1 betyder bara `inget pa porten`, inget fel i prod/testkod)

Nyckelord: granska.

Status: OK

## Forslag

1. Lagga en pre-commit-kontroll som verifierar att hashar i `startklart/config/pilotadmin.json` kan matcha nagon normaliserad kod (format-check pa sha256-hex, inte innehall) — fangar om nagon lagger in en okand strang som hash. Nytta: hindra 302:s rotorsak igen. Risk: lag — bara hex-regex.
2. `scripts/pilotkod.py lista-admin` som skriver ut `id` + forsta 8 tecknen i hashen for varje adminpost. Nytta: Max kan verifiera att ratt hash ligger i `pilotadmin.json` utan att oppna filen. Risk: ingen (ingen hemlighet lacker).

## HEAD

- Lokalt HEAD: `939882d4cf117a96b8701966ae14aedabc5dff74`
- origin/main: `939882d4cf117a96b8701966ae14aedabc5dff74`
- VPS: ej kontrollerad.
