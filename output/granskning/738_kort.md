# Kort granskning session 738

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
## BLL - omkorning - Status: OK
## BLM - rotorsak och forslag - Status: OK

## FORSLAG
- Kor en separat session som (a) mockar `/api/produkter/eldstad/varumarken` i `test_ordning_steg3_284._mock` och (b) ersatter `wait_for_timeout(400)` i `test_ag2_pilotrutan._rutta_och_init` med `wait_for_function` pa `eld-pilot-info`-synlighet. Dessa ar de smalaste rattningarna som tar bort rotorsaken utan att latta nagot villkor eller doja fel.
- Overvag att avvakta xdist-paralellism for Playwright-tyngda filer: kor de tyngsta separat i en tredje fas (likt `test_samtidighet_476`), eller kor dem med `--dist=loadfile` + lagre `-n`, tills mockarna ar pa plats. Hor INTE till 738.
