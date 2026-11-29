# Kort granskning session 375

## COMMITS
3bea080 docs(session375): kartlaggning fyra justeringar

## FALLNA KOMMANDON
- 2026-11-03T15:52:46Z exit=1 python3 -c from startklart.pilotkod_store import skapa_kod\; print\(skapa_kod\(\'kartlagg\'\,\'test\'\,None\)\)
- 2026-11-03T16:03:56Z exit=1 git add STATUS.md docs/status_arkiv.md output/spec/375_kartlaggning_resultat.md

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HA — KARTLAGGNING
Status: OK.
## HB — granska

## FORSLAG
- Flytta e2e-prod-skripten (output/e2e_prod_NNN/) och kartlaggningsbilder till en separat ignore-mapp som accepterar `git add` for andra artefakter, sa att man inte faller pa `git add` med en output-fil som ar gitignored. Nytta: avlagsnar en vanlig fallnad-rad ur granska. Risk: inga.
- Lagg till en `scripts/pilot_test_cookie.sh`-wrapper som skapar en pilot-kod + skickar POST + skriver cookien pa stdout. Nytta: slipper ad-hoc python-import som bara funkar nar funktionsnamn traffas; snabbare att komma igang med lokal server. Risk: ny fil kraver underhall.
- Innan Max godkanner punkt 1 (Fasadritning alltid synlig i stegmataren): bekrafta om KUNDFLODE=0-fallet (`test_kundflode_0_visar_fyra_steg_och_fasad_dolt` i `tests/test_fasad_forhandsvisning.py`) ocksa ska visa fem steg. Nytta: slipper en felskriven byggsession 377. Risk: ingen.
