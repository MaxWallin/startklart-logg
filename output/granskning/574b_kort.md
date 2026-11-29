# Kort granskning session 574b

## COMMITS
314703b Planritning: rubrik med vald skala (574b)

## FALLNA KOMMANDON
- 2026-11-20T21:12:14Z exit=127 python -m pytest tests/test_planritning_rubrik_574b.py tests/test_planritning_574.py tests/test_planritning_565.py tests
- 2026-11-20T21:12:17Z exit=1 python3 -m pytest tests/test_planritning_rubrik_574b.py tests/test_planritning_574.py tests/test_planritning_565.py test

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_planritning_rubrik_574b.py (ny)
- Write tests/test_planritning_rubrik_574b.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AOR — andring
Status: OK
## AOS — tester och avslut
Status: OK

## FORSLAG
- Spec 574b sade att `1:125` landar for JARVEN 17,5 x 27 med auto_skala.
Det stammer inte pa dagens kod (`1:150` landar). Antingen uppdatera
auto-eskaleringens trosklar, eller strik rubrikens antagande i 574b.
- Overvag att dokumentera vilken skala som ges for olika bbox i
`docs/ref/frontend.md` (eller liknande) sa framtida pilotlistor inte
ar avhangiga observations-ar fran en enskild rapport.
