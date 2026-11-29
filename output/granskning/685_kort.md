# Kort granskning session 685

## COMMITS
Gren: origin/natt/2026-11-29 (ur rapport.md)
aab4184 Skordare 685: niva 1 for 290 + 0117-regel

## FALLNA KOMMANDON
- 2026-11-29T00:06:23Z exit=127 python -c import sys\; sys.path.insert\(0\, \'scripts/skordare_290\'\)\; import kalibrera\; print\(kalibrera.skord_ord\(

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFX - grund
Status: OK
## BFY - 0117-regel och kor_290.py
Status: OK
## BFZ - korning, kalibrering och avslut
Status: OK

## FORSLAG
- Flera avvikelser pekar pa generiska bygglovssidor utan sektion for eldstad; en andra pass som foljer mest-handling-ord-lanken fran sida med bara "eldstad" i rubrik skulle sanka "inte_eldstadsspecifik" i 128 kommuner.
- 23 kommuner saknar webbplats i config/kommun_register.csv; en spec som fyller i de 23 fran kommun-DB/SKR-registret skulle hoja a-malet mot niva 1.
- 0186 Lidingo och 0183/0184 ger 'utover:konstruktionshandling' - verifiera med regelexpert om vi vill ha den som grund for de kommunerna, eller forvanta det som normal avvikelse.
