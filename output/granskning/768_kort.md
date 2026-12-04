# Kort granskning session 768

## COMMITS
3be60cb Ko 767: rules/sektion.py sektionsritning_niva (ingen kundpaverkan)
67c8bfb Ko 768: MATRIS 0127/0138 fullstandiga + test_pilotklart forvantan

## FALLNA KOMMANDON
- 2026-12-03T19:03:17Z exit=1 ls /Users/max/StartKlart/data/byggr/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BOO - MATRIS-posterna (0114, 0127, 0138) + git status
Status: OK
## BOP - 0127/0138 fullstandiga + test_pilotklart forvantan
Status: OK
## BOQ - Hela sviten en gang
Status: OK
## BOR - Tva commits + push
Status: OK

## FORSLAG
- Nar ritmotor sektion/gavel ar klar (0114 KAND LUCKA) kan 0114 tas med i testfastigheter och sviten ocksa inkludera 0127/0138 for e-tjanst-mockade kontroller.
- MATRIS-posterna for 0127/0138 anvander idag byggstart:None (matchar 0184/0114-monstret); nar pilot aktiveras: byt mot en dict som JSON:en beskriver (frivillig, format None) eftersom e-tjansten faktiskt har ett byggstart-falt.
- bilagor_kravs_ids for 0127 inkluderar inte 'fasadritning' (lage=kravs_om_ny_skorsten) och for 0138 inte 'fasadritning' (lage=kravs_om_utanpaliggande). Nar kand_lucka-flaggan tas bort behovs kanske en separat markering for villkorligt-kravs.
