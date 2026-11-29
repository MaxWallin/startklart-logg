# Kort granskning session 588

## COMMITS
7034fee Natt: svit.sh vagrar vid KUNDFLODE=1-server (587)

## FALLNA KOMMANDON
- 2026-11-22T05:34:35Z exit=2 python3 scripts/granska.py --bas ebff6aa

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AQH - Forkontroll
Status: OK
## AQI - Sla ihop
Status: OK
## AQJ - Avslut
Status: OK

## FORSLAG
- `scripts/granska.py --bas X` utan `--session` ger `exit=2` och hamnar bland FALLNA KOMMANDON i nasta granskning. Att lata `--bas` vara ensamt tillatet, eller att default-plocka sessionsnummer fran katalogen `output/korningar/`, skulle minska det stodbruset. Specifikationen AQJ skriver dessutom bara `granska.py med --bas ebff6aa` - konsekvent form kraver `--session` som obligatorisk.
