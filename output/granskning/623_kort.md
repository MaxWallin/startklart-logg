# Kort granskning session 623

## COMMITS
fb207d8 Fastighetsnamn ur Lantmateriet (623 AWM)
2adf63b Konstruktionshandling i 2580/2321 profiler (623 AWL)

## FALLNA KOMMANDON
- 2026-11-24T17:45:30Z exit=2 grep -n trakt\\\|fastighet /Users/max/StartKlart/startklart/generators/fullmakt.py
- 2026-11-24T17:49:41Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_fastighetsnamn_lm_623.py /Users/max/StartKlart/tests/test_grundprofil
- 2026-11-24T17:51:55Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py /Users/max/StartKlart/tests/test_kommunspecifika_
- 2026-11-24T17:52:04Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py::test_baslinjen_ar_identisk --tb=long
- 2026-11-24T17:52:22Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunspecifika_handlingar_602.py::test_d_zip_speglar_guide_och_mejl 
- 2026-11-24T18:06:42Z exit=1 python3 -c $'\nimport os, zipfile\nfrom startklart.deps import OUTPUT_DIR\n# Latest dir\nd = \'/Users/max/StartKlart/out
- 2026-11-24T18:07:43Z exit=1 python3 -c $'\nimport os, pypdf\nd = \'/Users/max/StartKlart/output/eldstad_taby_lahall_12_9_3c7ab567\'\nfor f in [\'kun
- 2026-11-24T18:07:46Z exit=1 ls /Users/max/StartKlart/output/eldstad_taby_lahall_12_9_3c7ab567
- 2026-11-24T18:32:38Z exit=1 ls /Users/max/StartKlart/output/korningar/623/\*.log
- 2026-11-24T18:32:38Z exit=1 ls /Users/max/StartKlart/output/korningar/623/\*.log

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fastighetsnamn_lm_623.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AWL - konstruktionshandling i profilen
Status: OK
## AWM - fastighetsnamn ur Lantmateriet
Status: OK
## AWN - prova
Status: OK
## AWO - avslut
Status: OK

## FORSLAG
- Rivning/materialinventering anvander fortfarande inmatad trakt i `full_beteckning` (`startklart/routes/rivning.py:117` + `:273`, `generators/rivningsplan.py`, `generators/materialinventering.py`). Samma rattning som AWM bor goras dar om rivning-flodet utokas till en kommun med å/ä/ö i trakten.
- `generate_fullmakt` (`startklart/routes/eldstad.py:1272`) far fortfarande inmatad `trakt`. Pilotens OMBUDSMODELL='ingen' -> ej aktuell; byt till `_trakt_lm` nar ombudsflodet gar igen.
- `test_kommunprofil_571.py` ar en sparrtest mot fixturen `tests/fixtures/kommunprofil_baslinje_571.json`. Varje gang en kommunprofil andras maste fixturen uppdateras manuellt. Overvag ett hjalpskript `scripts/uppdatera_baslinje_571.py` sa att folk inte ravagar runt sparren.
