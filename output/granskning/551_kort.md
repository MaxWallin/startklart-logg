# Kort granskning session 551

## COMMITS
d6aad67 551: vack Neon fore server.sh/svit.sh startar servern

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AHO — uppvarmning: Status: OK
## AHP — avslut: Status: OK

## FORSLAG
1. Overvag att lagga vack_neon.py aven i `scripts/svit.sh` innan ens den initiala `halsa`-kollen — just nu kor sviten inte vack_neon.py om servern raknas som halsosam vid start, vilket kan dolja en kallstartskansla efter lang pysa (idag hoppar vi over det eftersom servern redan ar igang).
2. `scripts/vack_neon.py` loggar inte vilken forsok som lyckades. En valfri `--verbose` kunde skriva `forsok=N sek=X` for felsokning utan att avsloja DSN.
3. `tests/test_docs_storlek.py` ger inte varning innan grans naddes. Utvidga med en soft-grans pa 90 % (18000 B) som varnar men inte faller.
