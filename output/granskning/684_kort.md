# Kort granskning session 684

## COMMITS
da6f0af docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-28T18:13:47Z exit=1 lsof -ti:8000 -sTCP:LISTEN
- 2026-11-28T18:13:50Z exit=1 pgrep -f svit.sh
- 2026-11-28T18:42:48Z exit=127 python -m pytest tests/test_larm_683.py tests/test_skydd_631.py tests/test_skydd_632.py tests/test_skydd_632b.py tests/t
- 2026-11-28T18:56:17Z exit=2 python3 /Users/max/StartKlart/scripts/granska_kort.py --session 684 --bas fd177e3

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFS - forkontroll
Status: OK
## BFT - deploy
Status: OK
## BFU - kontroll efter deploy
Status: OK
## BFV - dokumenten
Status: OK
## BFW - avslut
Status: OK

## FORSLAG
- Larmet (683) ar nu skarpt i produktion men otestat: forsta riktiga pilotkod som overstiger 6 kommuner/dygn eller 20 genereringar/dygn ska utlosa mejl till `LARM_MEJL_TILL`. Oppna gront-blickar pa `[larm] typ=` i loggen 1-2 ganger om dagen under pilotveckan.
- `docker compose logs` visar fortfarande varningen `the attribute 'version' is obsolete`. Ingen funktionell paverkan; kan tas bort vid nasta andring av `docker-compose.yml` (men inget krav i 684).
- ERROR-rakningen efter deploy var 1 (konstant sedan 600 enligt tidigare rapporter) - ingen aktion.
SAMLAT
