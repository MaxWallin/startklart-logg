# Kort granskning session 682

## COMMITS
fd177e3 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-28T15:28:30Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_682/kor.py
- 2026-11-28T15:31:12Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_682/kor.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFK - forkontroll
Status: OK
## BFL - deploy
Status: OK
## BFM - kontroll efter deploy
Status: OK
## BFN - dokumenten
Status: OK
## BFO - avslut
Status: OK

## FORSLAG
- **Minifiering av e2e-kontroller:** De tva minifieringsanpassningarna som behovdes i `output/e2e_prod_682/kor.py` (hantera `\xXX` i `_dekoda_js`; dubbla citattecken i PILOTKOMMUNER-regexen) ar enkla justeringar som borde flyttas in i e2e-mallen eller den namngivna hjalpmodulen, sa att framtida sessioner inte behover upptacka samma sak igen. Alternativt kan spec-regeln "AVVIKELSE-min" noteras tydligt i e2e-mallens doc-strang.
- **Migration 006 okord sedan session 600** - `006_doktyp_produktblad.sql` har vantat i 13 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutan efter deploy = 1** (konstant sedan 600; var 0 i 679). Ingen aktiv atgard, men den file som loggar kan undersokas nar tid finns.
- (ac)/(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy sedan flera sessioner. Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.
