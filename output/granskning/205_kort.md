# Kort granskning session 205

## COMMITS
02075b5 fix(session205): e2e_205-skript placerar klick inuti byggnadspolygonen

## FALLNA KOMMANDON
- 2026-10-19T15:46:39Z exit=1 ls /Users/max/StartKlart/tests/fixtures/\*.pdf
- 2026-10-19T15:48:04Z exit=1 python3 scripts/e2e_205.py
- 2026-10-19T16:46:39Z exit=1 ps aux
- 2026-10-19T17:11:07Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-19T16:46:39Z  1 skipped (hel svit)
- 2026-10-19T16:48:45Z  1 skipped (hel svit)
- 2026-10-19T17:01:52Z  2300 passed, 1 skipped, 54 warnings in 1256.35s (0:20:56)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IR — baslinje
## IS — återskapa lokalt
## IT — orsak och rättning
## IU — avslut

## FORSLAG
1. Flytta polygoncentroid-placeringen fran `scripts/e2e_205.py` till en delad helper i `scripts/e2e_hjalp.py` sa att `scripts/e2e_prod.py` och framtida e2e-skript inte itererar fram till samma bug.
2. `scripts/e2e_203_kakelugn.py` (ospårad) kan ersattas av eller importera placeringshjalpare fran `scripts/e2e_205.py` sa att nasta deploy-kontroll inte lider av samma felplacering.
3. Lagg till en lokalt-korande Playwright-test `tests/test_kakelugn_e2e_205.py` som gar hela vagen fran steg 1 till zip-nedladdning med `KUNDFLODE=1` (idag taktar `tests/test_e2e_prod_194.py` bara skript-logiken via mock Page).
HEAD lokalt: `02075b534ef7db618ed8dec06284a8908315ece1`
origin/main: `02075b534ef7db618ed8dec06284a8908315ece1`
VPS: ej kontrollerad (inga serverkommandon).
