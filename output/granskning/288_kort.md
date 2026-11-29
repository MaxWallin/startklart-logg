# Kort granskning session 288

## COMMITS
098f1c3 docs: session 288 migration pilotkod

## FALLNA KOMMANDON
- 2026-10-26T18:08:16Z exit=1 python3 output/e2e_prod_288/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_288/0160

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## VR — förkontroll
Status: OK
## VS — migration och koder
Status: OK
## VT — kontroll i produktion
Status: OK (migrations OK; punkt 1-5 alla gick igenom)
## VU — avslut
Status: OK

## FORSLAG
1. **Lägg in `migrate.py --apply` automatiskt i deploy-skriptet eller låt `/health` 503:a tills migrationerna är körda.** Session 287 missade migrationen och sajten var stängd för alla i ~1 dygn innan session 288 rättade det. En `docker compose exec web python3 scripts/migrate.py` i spec-steg VM för deploy-sessioner (jfr `docs/ref/ko.md`) hade räckt.
2. **Lägg till `--rokkanal/--takform/--vagghojd/--taklutning/--skorsten-over-nock` som default-flaggor i `output/e2e_prod_NNN/kor.py`.** Session 288s första e2e-försök föll för att wrapper-skriptet inte sätter dem. En kommentar i filen hade räckt för att nästa session skulle komma ihåg.
3. **Lägg till en Senast använd + Antal-räknare på `/pilotkoder`-tabellen.** Max behöver se vilka pilotkoder som faktiskt används i Norrtälje för att veta vilka firmor som har kommit igång — kolumnerna finns redan i `pilotkod`-tabellen, UI:t läser dem bara inte.
