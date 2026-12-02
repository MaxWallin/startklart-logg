# Kort granskning session 725

## COMMITS
Gren: origin/natt/2026-12-01 (ur rapport.md)
e07793a Skordare 725: pass2_godkand med stark signal och script bort
f8172fb Skordare 722: skarpare vinnarvillkor i andra passet

## FALLNA KOMMANDON
- 2026-12-01T00:45:53Z exit=1 bash -c for k in 0115 0117 0123 0160 0162 0163 0186 0188 2321 2380 2580\; do \[ -f output/kartlaggning_706/andra/\$k.jso

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJX - nytt villkor
Status: OK
## BJY - omprovning och avslut
Status: OK

## FORSLAG
- Omprova_pass2 processar en kod tva ganger om den flyttas fran andra/ till .avvisad/ under samma kornings forsta loop; bygg en sedda-mangd pa kod sa att andra passet (over .avvisad/) hoppar over just-flyttade filer.
- 2321 Are och 2380 Ostersund ligger nara granserna i kalibreringen (3/5 resp 1/5 BAG-ord); overvag en kortlista med profilbaserade bilagerubriker som ej fangas av HANDLING_ORD i dag.
- 0163 Taby/Sollefte ger inga bilaga_rader pa sidan (robots_disallow); bevaka om det blockerar mer an en kalibreringsmatris framover.
