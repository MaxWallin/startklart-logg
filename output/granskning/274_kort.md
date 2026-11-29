# Kort granskning session 274

## COMMITS
5bbcc53 feat(session274): modern flamma pa eldstad-kortet pa startsidan

## FALLNA KOMMANDON
- 2026-10-25T08:40:14Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-25T08:37:21Z  2636 passed, 5 skipped, 57 warnings in 1827.88s (0:30:27)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_eldstad_flamma_274.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TI — baslinje
Status: OK
## TJ — flamma pa Eldstad-kortet
Status: OK
## TK — avslut
Status: OK

## FORSLAG
1. Lagga till en `scripts/server.sh verify-fri` som returnerar exit 0 nar port 8000 ar fri — da slipper vi `lsof -i :8000` som faller med exit 1 och forsmutsar granskningens 'FALLNA KOMMANDON'.
2. Bygga om 273:s TD-bevisbild-kontroll till ett Playwright-test som laddar fastigheter med minst tva byggnader via mock och validerar att komplementbyggnadens SVG har 24x24 medan smahusets har 34x34 — da fangas framtida regressioner i ikonstorleken.
