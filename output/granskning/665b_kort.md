# Kort granskning session 665b

## COMMITS
7c8a882 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-27T12:53:24Z exit=1 ls /tmp/svit_665.log
- 2026-11-27T12:53:25Z exit=1 pgrep -f svit.sh 665
- 2026-11-27T13:32:59Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q -rs --no-header

## SVITEN
- 2026-11-27T13:22:26Z  4433 passed, 10 skipped, 51 warnings in 1546.94s (0:25:46)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BDF — forkontroll
Status: OK
## BDG — deploy
Status: OK
## BDH — kontroll efter deploy
Status: OK
## BDI — dokumenten
Status: OK
## BDJ — avslut
Status: OK

## FORSLAG
- **Migration 006 fortfarande okord sedan session 600** — `006_doktyp_produktblad.sql` har vantat i 9 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1** kan undersokas nar tid finns; har inte orsakats av 665.
- (ac)-AVVIKELSEN "branschstandard" ligger kvar som filnamn i SVG-lanken i index.html sedan flera deploys. Ingen effekt pa kunden, men AVVIKELSE varje gang. Overvag att byta namn pa SVG-filen.
- (h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy (modeller-API saknar dop_sha256/dop_url, zip saknar arende.json, eld-skorsten-over-nock borttaget sedan 567). Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.
