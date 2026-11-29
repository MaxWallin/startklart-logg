# Kort granskning session 690

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
- 2026-11-29T09:25:13Z  378 skipped (hel svit)
- 2026-11-29T09:25:36Z  378 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BGL - diagnos: diagnos
Status: OK
## BGM - applicera och riktat: tester
Status: OK
## BGN - svit och commit: SAMLAT
Status: STOPP (inte gronk - ingen commit, filerna aterstallda)

## FORSLAG
- Miljofelet ar reproducerbart: live_server-fixturen (tests/test_rivning_ui_439.py och motsvarande fixtures bakom Page.goto 60 s timeouts) startar in-process uvicorn mot startklart.server:app, vars lifespan gor kolla_migrationer() mot Neon FORE /health blir svarbar. Med xdist -n 4 kor 4 uvicorn-lifespans samtidigt -> rakar over 30 s.
- Snabb atgard (kodandring utanfor denna sessions ram): satt NEON_DATABASE_URL='' i conftest.py innan kolla_migrationer importeras, eller lat kolla_migrationer bara koras om PILOTSPARR skulle kravd DB. Alternativt: late lifespan skippa DB-kontroll nar STARTKLART_OUTPUT_DIR ar satt (vilket conftest redan satter) sa testerna aldrig ar beroende av Neon.
- Alternativt (minsta kod): hoj fixturens frist fran 30 s till t.ex. 90 s, och Page.goto-timeouten i conftest fran 60 s - men det doljer bara symtomet.
- Patchen i output/parkerat_689/689_diff.patch ar korrekt: de 6 A-matt-relaterade testfilerna blir alla gorna (86 passed). Enbart miljofelet blockerar commit.
