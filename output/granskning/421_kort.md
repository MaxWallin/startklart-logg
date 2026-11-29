# Kort granskning session 421

## COMMITS
8e572cf docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-06T09:55:52Z exit=2 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose exec -T web ls data/regler docs/regler

## SVITEN
- 2026-11-06T09:48:49Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NL — förkontroll
Status: **OK**. passed.
## NM — deploy
Status: **STOPP** (`data/regler` saknas i containern — `.dockerignore` utesluter `data/`; återställning utförd). migrations.
## NN — kontroll efter deploy
Status: **EJ KÖRD** (NM STOPP, återställning utförd — inga kontroller mot ett ej deployat 400-420). e2e_prod_421.
## NO — dokumenten
Status: **AVVIKELSE** (deploy rolled back, docs uppdaterade med rollback-information). COMMITS.
## NP — avslut
Status: **OK**. granska.

## FORSLAG
1. Lägg `!data/regler/` i `.dockerignore` (följer samma mönster som `.gitignore` efter 406). Utan det följer `data/regler/*.json` aldrig med in i Docker-image, och 406-regelregistret kan inte laddas i produktion.
2. Lägg till NL-regel som läser själva `.dockerignore`-filen (inte bara diffen) och kontrollerar att varken `docs/` eller `data/` utesluts. Nuvarande regel om "diff tom" missade att pre-existerande rad `data/` redan uteslöt det nya `data/regler/`.
3. Lägg till sanity-check på serverside efter bygge: `docker compose exec -T web ls data/regler` innan `/health`-kontroll, så att tomma regelkatalogen upptäcks tidigt istället för först under e2e.
