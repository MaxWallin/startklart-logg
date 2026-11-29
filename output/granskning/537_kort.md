# Kort granskning session 537

## COMMITS
e3518de docs: uppdatera CLAUDE.md och STATUS.md
d8c6514 537: planritning far namnruta, norrpil och skalstock (A-01, blad 1/1)

## FALLNA KOMMANDON
- 2026-11-14T14:39:21Z exit=2 grep -l Planritning_exempel_Lahall_12_9.pdf\\\|generate_planritning /Users/max/StartKlart/output/exempel_523/

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_planritning_namnruta_537.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AET — andring
Status: OK.
## AEU — dokument
Status: OK.
## AEV — avslut
Status: OK.

## FORSLAG
- Namnrutan (fasadens funktion aterbrukad) satter paperstorlek i Skala-faltet (t.ex. '1:100 (A3)'). Ta stallning till om 'A4|A3' i parentesen ska tas bort i fallet nar paperhandeln kan vaxla A4 → A3 beroende pa byggnadsstorlek (ex: planritning Lahall 10,6x13,7 landar nu pa A3 istallet for A4 — namnrutan hinner krocka med byggnaden pa A4).
