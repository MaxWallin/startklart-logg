# Kort granskning session 646

## COMMITS
aefb0ac docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-26T17:35:04Z exit=1 python3 -c import requests\; r = requests.get\(\'https://startklart.se/health\'\, timeout=10\)\; print\(r.status_code\, 
- 2026-11-26T17:41:49Z exit=2 grep -n skorsten_x_m\\\|skorsten_y_m\\\|placement_x /Users/max/StartKlart/startklart/api/generate_eldstad.py
- 2026-11-26T17:48:10Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-26T17:48:34Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-26T17:49:32Z exit=2 python3 /Users/max/StartKlart/scripts/granska_kort.py --session 646 --bas a44bf21

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAR — forkontroll
Status: OK
## BAS — deploy
Status: OK
## BAT — kontroll efter deploy
Status: OK
## BAU — dokumenten
Status: OK
## BAV — avslut
Status: OK

## FORSLAG
- **Migration 006 fortfarande okord sedan session 600** — `006_doktyp_produktblad.sql` har vantat i 8 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1** kan undersokas nar tid finns; har inte orsakats av 645.
- Spec BAR sa "listar bara filer bland" vitlistan som tillat output/korningar/645/ och static/js/eldstad.js; a850dcd rorde bara 2 av dessa (de obligatoriska). Tolkning: delmangd ar OK, STOPP galler bara om commit ror en fil UTANFOR listan.
