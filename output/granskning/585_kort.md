# Kort granskning session 585

## COMMITS
ebff6aa docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-21T16:09:53Z exit=1 pgrep -f svit.sh 585
- 2026-11-21T17:02:51Z exit=1 bash -c git add CLAUDE.md STATUS.md docs/status_arkiv.md output/korningar/585/ output/e2e_prod_585/

## SVITEN
- 2026-11-21T16:30:55Z  4012 passed, 9 skipped, 51 warnings in 1520.13s (0:25:20)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## APX — forkontroll
Status: **OK**. Nyckelord: passed.
## APY — deploy
AVVIKELSE (aterkommande fran 536c/561c/565j/573/579): ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken). Fortsatter per spec (AVVIKELSE, ej STOPP).
## APZ — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Status: **OK** (med AVVIKELSE (h), (k), (l) – samma som 579/565j, aterkommande). Nyckelord: e2e_prod_585.
## AQA — dokumenten
## AQB — avslut

## FORSLAG
- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern. AVVIKELSE sedan 536c/561c/565j/573/579. Sakert fix: lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) aterkommer som AVVIKELSE varje deploy. Antingen lagg till dem eller stryk kontrollerna i e2e-mallen.
- (r)-fragan andrades av 577 utan att nagon uppdaterade `output/e2e_prod_*/kor.py`-mallen; detta fick kor.py att falla pa (r) innan jag rattade till `Går skorstenen rakt upp ovanför eldstaden?`. Overvag att plocka fragetexten ur `static/index.html` dynamiskt i mallen, eller bumpa `kor.py`-versionen nar fragan andras.
- Cacheversionen var `20261121e` i produktion (sex bumpar sedan 578:s `20261121a`). 579-mallen hade hardkodad `== '20261121a'`; jag bytte till regex `20261121[a-z]`. Overvag att alltid lasa versionen ur lokalt `static/index.html` istallet for att hardkoda.
- Svitlogg-raden `SVIT MEJL_TRANSPORT=mock` (svit.sh:38) hamnade inte i `/tmp/svit_585.log` pa grund av race med nohup:s trunkerande `>` redirect. Skriv `svit.sh` sa att raden skrivs via append med explicit flush fore nohup-anropet, eller lagg raden i den inre nohup-process-outputen.
