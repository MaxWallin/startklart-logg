# Kort granskning session 726b

## COMMITS
589e824 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-12-01T07:23:53Z exit=1 ls /Users/max/StartKlart/output/ -la

## SVITEN
- 2026-12-01T07:13:37Z  4612 passed, 10 skipped, 51 warnings in 1557.33s (0:25:57)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJZ — förkontroll
Status: OK. Nyckelord: passed.
## BKA — deploy
Status: OK. Nyckelord: migrations.
## BKB — kontroll efter deploy
Status: AVVIKELSE. Nyckelord: e2e_prod_726b.
## BKC — dokumenten
Status: OK. Nyckelord: COMMITS.
## BKD — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- (bj1+bj2) Kundguiden för 0186 Lidingö och 2380 Östersund renderas fortfarande på 2 sidor, trots commit-rubriken "kundguiden en sida för alla 10". `tests/test_kundguide_z3.py::_KODER` täcker enligt 718:s förslag bara 5 av 10 kommuner (0115, 0117, 0160, 0162, 0188). Utöka `_KODER` till alla 10 (lägg till 0123, 0163, 0186, 2380, 2580) så att commit-rubriken verifieras maskinellt. Om någon kommuns tabell inte ryms behöver `_bygg_fritext_std`/noterna förkortas eller `_valj_skala` tillåta lägre `z` än 0,82.
- (bj4) 0186 Produktinformation-regeln kan inte verifieras maskinellt med pilotens testprodukt eftersom "Testtillverkare/Testmodell" saknar monteringsanvisning i registret. Lägg ett e2e-steg som använder en verifierad produkt med känd monteringsanvisning (eller en fixture i tests/test_produktblad_720.py som direkt kontrollerar att `rules/bilagor.py` lägger monteringsanvisning i Produktinformation-fältet för 0186).
- (ERROR-räknaren) `docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` returnerar 1 konstant sedan 600 (sju deploys). Lägg en spec-rad som räknar bort kända mönster (t.ex. en grep mot kända icke-blockerande ERROR-strängar) så att riktiga ERROR syns.
SAMLAT
