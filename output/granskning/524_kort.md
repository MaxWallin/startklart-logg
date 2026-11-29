# Kort granskning session 524

## COMMITS
424ee8f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-13T20:17:26Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_524/kor.py
- 2026-11-13T20:19:22Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_524/kor.py
- 2026-11-13T20:20:02Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_524/kor.py
- 2026-11-13T20:21:36Z exit=1 python3 -c $'\nimport os, sys, hashlib\nsys.path.insert(0, \'/Users/max/StartKlart\')\nos.chdir(\'/Users/max/StartKlart\
- 2026-11-13T20:28:21Z exit=1 python3 /Users/max/StartKlart/scripts/kontrollera_integritet.py

## SVITEN
- 2026-11-13T20:03:36Z  9 skipped (hel svit)
- 2026-11-13T20:03:44Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ADD — forkontroll
## ADE — deploy
## ADF — kontroll efter deploy
## ADG — dokumenten
## ADH — avslut

## FORSLAG
1. `kontrollera_integritet.py` rapporterar 3 FEL som funnits sedan fore 518. De paverkar inte 522-deployen. Forslag: skript for att markera om 6 PERMETER SMOOTH AIR fran kandidat -> verifierad (eller faststalla att de ska forbli kandidat); dessutom ratta DOP-parserns stod for `DOPSE-T450-CPR-265403`-formatet sa att NVI 3000-raderna slutar flagga FEL.
2. `test_etiketter_overlapp_362` (iphone-vast-inzoomat 'Innervägg'/'< 1 m') har fallit flera sessioner i rad pa forsta omgangen men gatt pa andra omkorning. Rotorsak: rendering-timing i Playwright. Forslag: egen fixture som waits pa `#eld-pil-label`-renderingen eller flytta till separat suite.
3. (f) utdata visade att skorsten-API:et returnerar `visningsnamn` lika med `modell` for NVI, vilket bekraftar 518-namnbytet. Overvag att granska att visningsnamnet alltid ar det kortare DoP-namnet i stallet for maskinbenamningen.
