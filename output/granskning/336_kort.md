# Kort granskning session 336

## COMMITS
e343000 feat(session336): flamma i planritningens eldstadssymbol

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_flamma_planritning_336.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BY — ändring
Status: OK
## BZ — avslut
Status: OK

## FORSLAG
1. `scripts/granska.py` matchar `patch(` oberoende av föregående tecken och triggar false positives för funktionsnamn som slutar på `...pathpatch(`. En snäv regex (`\b(mock\.)?patch\(`) skulle minska bruset utan att släppa igenom verkliga mockningar.
