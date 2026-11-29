# Kort granskning session 417

## COMMITS
5ad61c4 417: test_rattning_416 hermetisk - unpkg och OSM-mocklares i page.route

## FALLNA KOMMANDON
- 2026-11-06T08:17:23Z exit=1 env KUNDFLODE=1 python3 -m pytest output/e2e_417/test_416_med_logging.py -q --tb=short
- 2026-11-06T08:18:51Z exit=1 env KUNDFLODE=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -q --tb=sho
- 2026-11-06T08:31:25Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MX — baslinje och orsak
Status: OK
## MY — rattning
Status: OK
## MZ — avslut
Status: OK

## FORSLAG
1. Flytta `_blockera_externa` till en fixture i `tests/conftest.py` sa alla Playwright-tester faller tillbaka pa `fulfill` istallet for `abort`; nagra browser-timeouts kvarstar nar `abort` lamnar handlern tidigt.
2. Byt ut `unpkg.com/leaflet` i `static/*.html` mot en lokal kopia av Leaflet i `static/vendor/` sa forsta sidbladdningen ar hermetisk fran start — tar bort hela klassen av efter-sviten-fel pa en gang.
3. Lagg till test i `tests/test_hook_rapport.py` som bevisar att Playwright-tester inte far hamta fran origo utanfor 127.0.0.1 (grep i `tests/` efter `unpkg.com`/`openstreetmap.org` utan omringande `page.route`/`r.abort`/`r.fulfill`).
