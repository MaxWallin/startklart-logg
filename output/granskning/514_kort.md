# Kort granskning session 514

## COMMITS
0f706ec docs: uppdatera CLAUDE.md och STATUS.md
98059ef 514: tester efter 512c (SQL-alias p., has_dop parametrisering)

## FALLNA KOMMANDON
- 2026-11-13T05:42:03Z exit=127 python -m pytest tests/test_dold_produkt.py -v
- 2026-11-13T05:42:04Z exit=127 python -m pytest tests/test_docs_storlek.py -v
- 2026-11-13T05:46:18Z exit=1 python3 -m pytest tests/test_skorsten_ren_473.py -v

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_dold_produkt.py (HEAD)
  - gammal: assert "NOT (specs ? 'dold')" in sql_sedd['sql']
  + ny: assert re.search(r"NOT \((p\.)?specs \? 'dold'\)", sql_sedd['sql']), \
- Edit tests/test_skorsten_ren_473.py (HEAD)
  - gammal: assert s['dop_sec'] == 'synlig', \
  + ny: assert s['dop_sec'] == forvantad_dop_sec, \

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ABZ (andring och test)
Status: OK
## ACA (avslut)
Status: OK

## FORSLAG
1. `tests/test_skorsten_ren_473.py::_SKIP` kontrollerar bara att servern svarar pa `/health`, inte att den startats med `KUNDFLODE=1`. Fem av fem Playwright-tester faller tyst i standardserver av den anledningen varje gang filen kors pa standardserver. Forslag: utoka `_server_up()` till att pinga ett `/api/pilot/status` eller pekare dar `KUNDFLODE` syns i svaret (eller lagg en separat miljokontroll) sa testerna skippas istallet for att falla nar `KUNDFLODE=1` inte ar satt. Nytta: en standardserver-korning av filen blir ren utan felmeddelande; CI-signalen blir tydligare. Risk: ingen produktrisk; andring enbart i test-fil.
2. Pa samma satt som 513:s preflight-forslag (ovanstaende) kunde en liten `scripts/preflight.sh <bas>..HEAD` som pa andringar i `startklart/routes/produkter.py` och `startklart/routes/eldstad.py` kor `test_dold_produkt.py` + `test_skorsten_ren_473.py` + `test_skorstenar_ofiltrerade_500.py` + `test_skorstenslista_ofiltrerad_512.py` lokalt fore push. Nytta: 512c/513/514-rundan hade fastnat i 512c-kon, inte vid 513-deploy. Risk: ingen.
