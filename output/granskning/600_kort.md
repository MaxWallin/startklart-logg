# Kort granskning session 600

## COMMITS
ae3138f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-22T17:03:55Z exit=2 grep -n migrate /Users/max/StartKlart/Dockerfile /Users/max/StartKlart/docker-compose.yml /Users/max/StartKlart/startkla
- 2026-11-22T17:03:58Z exit=1 ls /Users/max/StartKlart/docker-compose\*

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ARZ — forkontroll
Status: **OK**. Nyckelord: passed.
## ASA — deploy
AVVIKELSE (aterkommande sedan 536c): ingen `output`-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken). Fortsatter per spec.
## ASB — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Status: **OK** (med AVVIKELSE (h), (k), (l) som 585, aterkommande). Nyckelord: e2e_prod_600.
## ASC — dokumenten
## ASD — avslut

## FORSLAG
- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern (AVVIKELSE sedan 536c/561c/565j/573/579/585). Lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- Migrationen `006_doktyp_produktblad.sql` ar nu deployad som kod men okord mot Neon. Nasta sessions deploy bor koras med kommando for migration (eller sarskild spec).
- ERROR/Traceback 10m = 1 (var 0 i 585). Orsaken inte oppnad per spec; lagg till en ASA-rad for att visa de forsta 3 raderna sa att felen kan foljas upp i nasta deploy.
- Specens STOPP-regel ("passed >= 3930 OCH ...") avser summa over faserna, men prompten namner ocksa separat omkorning av fail-test; nasta deploy-spec bor referera till 598's forslag: "failed == 0 ELLER (failed == 1 och namn == test_etiketter_overlapp_362)" sa att tolkningen inte behover goras i rapporten.
- 591 tog bort `eld-montor-orgnr/namn/telefon/epost`-faltena, 597 la in bakatkompatibilitet i kontraktstestet. Nasta sessions test bor granska `static/index.html` for kvarvarande referenser till de borttagna id:na ocksa i JS, sa att UI och tester ar koharenta.
- Cacheversionen las i 585-mallen hardkodat (`20261121[a-z]`-regex); 600-mallen lases nu ur `main:s static/index.html` dynamiskt. Rekommendation: anvand samma mall framover for att undvika regex-bump per deploy.
