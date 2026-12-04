# Kort granskning session 765

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BOC — MATRIS last
Status: OK
## BOD — test aterstallt + 0127/0138 i MATRIS
Status: OK (aterrullat i BOE)
## BOE — svit + pilotklart --alla
Status: STOPP (AVVIKELSE: forvantat 3 KAND LUCKA, fick 1)
## BOF — Commit + push
Status: EJ KÖRD (BOE STOPP; speccens AVVIKELSE-regel)

## FORSLAG
- Lagg till 0127 (Botkyrka) och 0138 (Tyreso) som rader i
`config/testfastigheter.csv` innan MATRIS kompletteras. Da ger
`python3 scripts/pilotklart.py --alla` 17 PASS, 0 FAIL, 3 KAND LUCKA
som speccen forvantar. Alternativt uppdatera speccens forvantning
till "17/18 PASS, 0 FAIL, 1 KAND LUCKA" (dvs 0127/0138 kommer in i
MATRIS men ingenting korer dem). Antingen vagen kraver en ny session
som vidgar tillatna andringar.
- Testforsvagningen fran 33a4619 star kvar i
`tests/test_pilotklart_fasB_746.py::test_matris_tacker_alla_profil_kommuner`
efter git checkout. Testet ar inte aterstallt till versionen fran 88ba5cb.
