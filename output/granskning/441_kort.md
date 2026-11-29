# Kort granskning session 441

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-07T11:02:54Z exit=1 python3 -m pytest tests/test_rivning_avgift_228.py -q -rs

## SVITEN
- 2026-11-07T10:58:53Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QU — forkontroll
## QV — deploy
## QW — kontroll efter deploy
## QX — dokumenten
## QY — avslut

## FORSLAG
1. Testet tests/test_rivning_avgift_228.py::test_rivning_js_har_tre_avgiftsmeningar ska uppdateras eller tas bort. Session 436 tog bort avstandsvarningen och session 443 skrev om rivningens bedomning mot lagtexten — 'Avgift tas ut enligt kommunens taxa.' finns inte langre i rivning.js. Testet ar fran session 228 och har inte foljt med i refaktoreringarna. Forslag: korta ned testet (eller ta bort det helt om avgiftsmeningen inte langre hor till rivningens UI). Valj mellan: (a) uppdatera forvantningen till 0; (b) ta bort testet; (c) skriva om det mot nya texterna i rivning.js. Rekommendation: (c), eftersom det finns ett vardefullt kontrakt i att en avgiftsmening visas pa ratt stallen — men nu med ratt text ur de nya lagrummen.
2. Nasta session: fixa testet och kor om deployen med samma spec (441) eller en ny spec som refererar 441:s fallna test.
---
HEAD lokalt: 53a0301
origin/main: 53a0301
VPS: EJ KÖRD (QX git pull kordes inte eftersom QU STOPP)
