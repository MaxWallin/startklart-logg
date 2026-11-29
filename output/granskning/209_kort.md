# Kort granskning session 209

## COMMITS
ff75ab3 data(session209): 13 vikter inlasta i registret

## FALLNA KOMMANDON
- 2026-10-19T17:40:02Z exit=1 python3 -c $'\nimport csv, sys; sys.path.insert(0, \'.\')\nfrom startklart.db import query\n\nrows = list(csv.DictReader
- 2026-10-19T17:50:57Z exit=1 python3 -m pytest tests/ -q --no-header
- 2026-10-19T18:22:21Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-19T17:50:57Z  1 skipped (hel svit)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IV — baslinje och kontroll före
Status: OK
## IW — torrkörning
Status: OK
## IX — skrivning och kontroll
Status: OK
## IY — avslut
Status: OK

## FORSLAG
1. `inbox/vikt/forslag_202.csv` kan flyttas till `inbox/vikt/arkiv_202.csv` sa att framtida sessioner inte tror att 13 nya FORSLAG vantar pa `--apply`.
2. 60 verifierade eldstader saknar fortfarande vikt — en session 20X-skorda-script som laser produktsidorna (`jotul.com`, `contura.eu`) i stallet for anvisnings-PDF kan tacka de flesta Jotul + Contura utan EN 15250.
3. `scripts/hamta_saknad_vikt.py` loggar inte produkt-id for FORSLAG innan `--apply` — en `--torr-visa-ids`-flagga vore nyttig vid granskning.
