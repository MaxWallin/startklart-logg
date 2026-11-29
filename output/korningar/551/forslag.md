Overvag att lagga vack_neon.py aven i `scripts/svit.sh` innan ens den initiala `halsa`-kollen — just nu kor sviten inte vack_neon.py om servern raknas som halsosam vid start, vilket kan dolja en kallstartskansla efter lang pysa (idag hoppar vi over det eftersom servern redan ar igang).
`scripts/vack_neon.py` loggar inte vilken forsok som lyckades. En valfri `--verbose` kunde skriva `forsok=N sek=X` for felsokning utan att avsloja DSN.
`tests/test_docs_storlek.py` ger inte varning innan grans naddes. Utvidga med en soft-grans pa 90 % (18000 B) som varnar men inte faller.
