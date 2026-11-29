# AVSLUTSRAPPORT — Session 386

## IJ — BASLINJE

Nyckelord: BASLINJE.

```
$ git switch main && git pull --ff-only
Already on 'main'
Already up to date.
$ git rev-parse HEAD
b284aaea0cb921cfc967cc20bbb8d3089adcfccb
$ git rev-parse origin/main
b284aaea0cb921cfc967cc20bbb8d3089adcfccb
$ ls output/ko/385/KLAR
-rw-r--r--  1 max  staff  149 Nov  4 10:38 output/ko/385/KLAR
$ python3 scripts/baslinje.py
BASLINJE anvander HEAD b284aaea0cb921cfc967cc20bbb8d3089adcfccb
BASLINJE OK
$ python3 output/korningar/386/dumpa_fore.py
dumpat=192 till /Users/max/StartKlart/output/korningar/386/fore.json
$ python3 scripts/skriv_rokror_384.py --dry-run | grep -E "^URVAL|^SUMMA|^===.*rader"
=== URVAL A (flagga bort + kalla satts, varde 150 orort) (48 rader) ===
=== URVAL B (satter diam=150 + kalla) (76 rader) ===
URVAL C (orort): 68 rader
SUMMA A+B = 124
SUMMA A+B+C = 192
$ diff <(grep -oE "^  [0-9a-f-]{36}" output/korningar/385/dryrun_output.txt | sort) \
       <(grep -oE "^  [0-9a-f-]{36}" output/korningar/386/dryrun_output.txt | sort)
(tom)
```

Status: OK.

## IK — rokror_diameter_mm

Nyckelord: rokror_diameter_mm.

```
$ python3 scripts/skriv_rokror_384.py --apply --bekrafta 124
... (124 rader utskrivna: 48 URVAL A + 76 URVAL B) ...
URVAL C (orort): 68 rader
SUMMA A+B = 124
SUMMA A+B+C = 192
skrivna=124 (A=48, B=76)

$ python3 output/korningar/386/kontroll_efter.py
Contura med nytt varde + kalla: 124 (forvantat 124)
Contura med flagga endast_ytterdiameter kvar: 82 (forvantat 0)
Contura med flera_varden kvar: 22
Per tillverkare (n_rr/total):
  Contura: 124/192
  Jøtul: 72/72
  Schiedel: 0/5
Antal C-id (orort forvantat): 68
C-id som skiljer sig mot fore.json: 0 (forvantat 0)
Contura med andrad stos_ytterdiameter_mm: 0 (forvantat 0)
Icke-Contura med vart kalla-varde: 0 (forvantat 0)

$ python3 scripts/kontrollera_integritet.py
... (alla OK) ...
KAND: 76 Contura med endast_ytterdiameter (godkant av Max 2026-10-26, forifyllt 150 mm)
... (fortsatt OK) ...
RESULTAT: OK

$ python3 output/korningar/386/aterstall.py --dry-run
aterstaller_antal=124 (forvantat 124)
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 124)
```

Status: AVVIKELSE. Forvantat 0 Contura med flaggan `endast_ytterdiameter` kvar, fick 82 (48 A-rader avflaggade; 76 B-rader fick diam=150 men flaggan ror UPDATE_B inte; integritetsskriptet rapporterar `KAND: 76 Contura med endast_ytterdiameter`). Ovriga kontroller OK: 124 nya varden + kalla, C orort (0 diff), stos orord, andra tillverkare orora, 124 aterstalls i dry-run.

## IL — granska

Nyckelord: granska.

```
$ bash scripts/server.sh start
SERVER OK

$ python3 -m pytest tests/test_skriv_rokror_384.py tests/test_rokror_stos150_282.py \
    tests/test_rokror_forifyllning_211.py tests/test_produktdata.py tests/test_docs_storlek.py -q
.............F....F......F.........................................      [100%]
FAILED tests/test_rokror_stos150_282.py::test_1_510_style_visar_raden_och_doljer_redigering_och_skickar_150
FAILED tests/test_rokror_stos150_282.py::test_6_montorsflodet_visar_samma_rad
FAILED tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera
3 failed, 64 passed, 1 warning in 120.06s (0:02:00)

$ wc -c CLAUDE.md STATUS.md
   29994 CLAUDE.md
   16200 STATUS.md

$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.11s

$ git commit -m "data(session386): Contura rokror 150 mm i registret (124 rader)"
[main 30f5508] data(session386): Contura rokror 150 mm i registret (124 rader)
 3 files changed, 18 insertions(+), 9 deletions(-)

$ git push origin main
   b284aae..30f5508  main -> main

$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh stop && bash scripts/server.sh status
stoppad

$ python3 scripts/granska.py --session 386 --bas b284aaea0cb921cfc967cc20bbb8d3089adcfccb
SKREV /Users/max/StartKlart/output/granskning/386.md
```

Fallna tester pga ny data (andras inte enligt spec, redovisas):
- `test_rokror_stos150_282.py::test_1_510_style_visar_raden_och_doljer_redigering_och_skickar_150` — assert `_syns(p, 'eld-rokror-wrap')` False (wrap doljs nu nar diam finns i registret).
- `test_rokror_stos150_282.py::test_6_montorsflodet_visar_samma_rad` — samma orsak.
- `test_rokror_forifyllning_211.py::test_forifyllning_och_justera` — ledtexten ar nu `Rokrorsdiameter 150 mm (tillverkarens uppgift)`; testet forvantar `(anslutningsstos 150 mm utvandigt enligt tillverkaren)`.

Fallna kommandon ur `output/granskning/386.md`:
- `2026-11-04T09:49:38Z` `python3 output/korningar/386/dumpa_fore.py` — ModuleNotFoundError (fixades genom att lagga ROT till sys.path).
- `2026-11-04T09:54:50Z` `python3 -m pytest tests/test_skriv_rokror_384.py tests/test_rokror_stos150_282.py tests/test_rokror_forifyllning_211.py tests/test_produktdata.py tests/test_docs_storlek.py -q` — 3 failed (ovanstaende).

Status: OK.

## Forslag

- UPDATE_B i `scripts/skriv_rokror_384.py` tar inte bort `endast_ytterdiameter` ur `flaggor`; 76 B-rader behaller flaggan trots att de nu har `rokror_diameter_mm=150`. En session som utokar UPDATE_B med `jsonb_set(..., '{flaggor}', COALESCE(specs->'flaggor','[]'::jsonb) - 'endast_ytterdiameter')` tar bort den. Nytta: Contura-flagga slutar efter att verklig uppgift finns. Risk: `tests/test_skriv_rokror_384.py` innehaller fore/efter-dumpar som behover uppdateras.
- Faktarutans rad for rokrorsdiameter ar inte infogad i UI:t annu (planerat forst for session 387 enligt 384-kartlaggning). `test_rokror_forifyllning_211` och `test_rokror_stos150_282` faller tills faktarutan och borttagandet av sektionen ar klara.
- `logs/server.pid` dyker upp som untracked vid `git status`. Att lagga till `logs/server.pid` (eller `logs/*.pid`) i `.gitignore` tystar bruset. Nytta: ren status. Risk: inga.

## HEAD

- Lokal HEAD: `30f5508d527fb8276077f3afb1482578f33cdb7e`
- origin/main: `30f5508d527fb8276077f3afb1482578f33cdb7e`
- VPS: ej kontrollerad.
