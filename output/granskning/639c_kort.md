# Kort granskning session 639c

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
## BAR — forkontroll — STOPP
OK: V = en docs:-commit direkt efter aadd9ec.
## BAS — deploy — EJ KORD
## BAT — kontroll efter deploy — EJ KORD
## BAU — dokumenten — EJ KORD
## BAV — avslut — EJ KORD

## FORSLAG
- a73f437 (Skordare 637) commit innehaller aven output-filer (`output/kartlaggning_621/kandidater.json`, `output/korningar/637/rapport.md`) utover scripts/skordare_290/ och tests/test_skordare_621.py. Skordaren ror inte produkten, men spec 639c kraver strikt att bara dessa tva vagar far finnas i commiten. Antingen: (a) uppdatera spec att tillata output/-filer i skordare-commits (dessa ar arbetsartefakter, inte produkt), eller (b) berakna cherry-pick/omskrivning av historiken (ej lampligt).
- Den enklaste vagen framat ar sannolikt (a): spec-justering som anger att skordare-commits far innehalla output/-filer under motsvarande kartlaggnings-/korningsmapp.
- Ingen asikt om deploy — bara forkontrollen som fallt.
