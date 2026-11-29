# Kort granskning session 472

## COMMITS
a6cbde5 472: visa skorstensinformation i kundflodet som las-rad (KUNDFLODE=1)

## FALLNA KOMMANDON
- 2026-11-09T18:34:57Z exit=2 grep -n KUNDFLODE /Users/max/StartKlart/startklart/config.py
- 2026-11-09T18:36:21Z exit=1 python3 -m pytest tests/test_visa_skorsten_472.py -v -rs
- 2026-11-09T18:50:55Z exit=1 git add STATUS.md docs/status_arkiv.md startklart/routes/produkter.py static/index.html static/js/eldstad.js scripts/bil

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_visa_skorsten_472.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## VB — baslinje
Status: OK
## VC — andringar (KUNDFLODE=1)
Status: OK
## VD — tester, bilder, avslut
Status: OK

## FORSLAG
- API-posten for skorsten kunde kompletteras med `benamning` (14/14 i databasen) om Max vill visa produktkategori ("Flervaggig systemskorsten av metall") i las-raden. Spec tog inte upp detta, sa jag lamnade bort det.
- `material` och `ytterdiameter` ar 0/14 i registret. Innan de kan visas for kund behover sorteringsbotten fyllas pa i produktregistret.
- Fasadstegets las-rader ser sjalvklara ut nu nar jag tittat, men verifierat visuellt i steg 4-bilderna.
