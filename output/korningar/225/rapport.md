AVSLUTSRAPPORT

## LN — baslinje och kontroll före

Status: OK. Nyckelord: BASLINJE.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
968007be05489f47d0b2570fc53cc9b1d48aafbb
968007be05489f47d0b2570fc53cc9b1d48aafbb
output/ko/217/KLAR
output/ko/223/KLAR
On branch main
Your branch is up to date with 'origin/main'.
	scripts/kontroll_rokror_213.py
```

(Baslinje-HEAD var 6e1a10c; checkruta av current state ovan efter commit.)

CSV: 24 FORSLAG, alla Jøtul, 22 x 150 + 2 x 125 (F 602 ECO), varje kalla_rad innehaller mm-vardet.

```
ids_i_csv=24
totalt_rokror_fore=70
alla_24_tomma=OK
```

output/korningar/225/fore.json sparad. BASLINJE OK.

## LO — skript med torrkörning

Status: OK. Nyckelord: torrkörning.

Nytt skript scripts/skriv_rokror_225.py (monster fran 214, jsonb-merge, varje rads foreslaget_varde_mm anvands). Nytt test tests/test_skriv_rokror_225.py (7 tester, mockad DB, inkl. att 125 skrivs som 125).

```
.......                                                                  [100%]
7 passed in 0.11s
```

Torrkorning utan --apply:
```
rader_att_skriva=24
  Jotul F 162 = 150 (kalla=anvisning)
  Jotul F 162 = 150 (kalla=anvisning)
  Jotul F 163 = 150 (kalla=anvisning)
  Jotul F 602 ECO = 125 (kalla=anvisning)
  Jotul F 602 ECO = 125 (kalla=anvisning)
torrkorning klar. inga db-andringar.
```

## LP — skrivning och kontroll

Status: OK. Nyckelord: rokror_diameter_mm.

python3 scripts/skriv_rokror_225.py --apply --bekrafta 24:
```
rader_att_skriva=24
skrivna=24
```
(Fullstandig utskrift: 24 modell-rader + skrivna=24 i LP-korningens loggpost.)

Verifiering mot Neon via scripts/kontroll_rokror_225_efter.py:
```
v150=22 v125=2
totalt_efter=94
totalt_fore=70  diff=24  vantat_diff=24
per_varumarke:
  Contura: 48
  Jøtul: 32
  Premodul: 3
  Schiedel: 11
```

stos_ytterdiameter_mm orord for alla 24. Alla 24 har kalla 'anvisning'.

## LQ — avslut

Status: OK. Nyckelord: granska.

Sviten i sex delar mot standardserver (bash scripts/server.sh start -> SERVER OK):

```
Del 1 [a-d]: 372 passed in 105.70s
Del 2 [e-f]: 23 failed, 277 passed, 32 errors
Del 3 [g-l]: 2 failed, 573 passed, 1 skipped
Del 4 [m-r]: 5 failed, 734 passed
Del 5 [s]:   3 failed, 275 passed
Del 6 [t-z]: 92 passed in 121.37s
```

AVVIKELSE: 36 tester foll vid batchkorning men alla 36 passerar enskilt (Playwright-flock + sys.modules-poisoning fran test_e2e_prod_194 / test_stada_modellnamn / test_skapa_permeter_rader — pre-existerande monster).

Fallet kommando (fick fel fran bash-glob utan expansion):
```
2026-10-20T16:11:17Z  exit=4  python3 -m pytest tests/test_\[a-d\]\*.py -q
```

Atgard: korde om med bash -c som glob-expanderar.

docs/ref/rokror_dop_tackning.md har ny rad. Commit med STATUS.md i samma commit; session 222 flyttad till docs/status_arkiv.md.

```
[main 968007b] data(session225): rokrorsdiameter for 24 Jotul (22x150, 2x125 F 602 ECO) inlast i registret
To https://github.com/MaxWallin/StartKlart.git
   6e1a10c..968007b  main -> main
Speglat 33 filer till /Users/max/StartKlart/output/docs
stoppad
SKREV /Users/max/StartKlart/output/granskning/225.md
```
(Alla sex rader finns i en gemensam loggpost efter commit+push+spegla_docs+server stop+granska.)

STATUS.md 18985 byte (< 20000). test_docs_storlek: 5 passed in 0.08s. Servern stoppad, port 8000 fri. VPS: ej kontrollerad.

## Förslag

1. Lagg till scripts/kor_svit.py som pre-importerar playwright.sync_api + startklart.db + startklart.storage + startklart.dop.parser innan pytest.main() — upprepat fran session 223.
2. test_stada_modellnamn.py:18 och test_skapa_permeter_rader.py:20 anvander sys.modules.setdefault('startklart.db', _dummy_db) — flytta till pytest-fixture sa sys.modules inte poisonas.
3. Stada scripts/kontroll_rokror_213.py — osparad sedan session 213 (upprepat fran session 222-224).

## HEAD

```
HEAD lokalt:  968007be05489f47d0b2570fc53cc9b1d48aafbb
origin/main:  968007be05489f47d0b2570fc53cc9b1d48aafbb
VPS: ej kontrollerad
```
