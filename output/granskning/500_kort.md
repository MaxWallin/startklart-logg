# Kort granskning session 500

## COMMITS
2dca965 500: regressionstest for skorstenslistan (oavsett eldstad) + docs

## FALLNA KOMMANDON
- 2026-11-11T19:43:17Z exit=141 grep -rn PERMETER 25\\\|SMOOTH AIR /Users/max/StartKlart/
- 2026-11-11T19:46:59Z exit=1 python3 -m pytest tests/test_skorstenar_ofiltrerade_500.py -v --tb=short
- 2026-11-11T19:48:23Z exit=1 python3 -m pytest tests/test_skorstenar_ofiltrerade_500.py::test_api_sql_filtrerar_bara_pa_typ_status_och_varumarke -v -

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skorstenar_ofiltrerade_500.py (ny)

## BORTTAGNA ELLER SKIPPADE
- tests/test_skorstenar_ofiltrerade_500.py: @pytest.mark.skipif(not _server_up(), reason='kravs: localhost:8000')
- tests/test_skorstenar_ofiltrerade_500.py: @pytest.mark.skipif(not _server_up(), reason='kravs: localhost:8000')
- tests/test_skorstenar_ofiltrerade_500.py: @pytest.mark.skipif(not _server_up(), reason='kravs: localhost:8000')
- tests/test_skorstenar_ofiltrerade_500.py: @pytest.mark.skipif(not _server_up(), reason='kravs: localhost:8000')

## STATUS PER BETECKNING
## ZI — kartlaggning, orsak
Status: OK. Nyckelord: BASLINJE.
## ZJ — rattning
Status: OK. Nyckelord: verifierad.
## ZK — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Playwright-testerna i `test_skorstenar_ofiltrerade_500.py::test_lista_*` (Playwright-delen) ar mycket starkt beroende av att Neon-databasen har NVI 3000 T450 + Combi verifierade. Om nagon verifieringsandring skulle avmarkera dem skulle testerna falla; overvag att i framtiden mocka ut `/api/produkter/skorsten/*` i de testerna for isolering, pa samma satt som `test_visa_skorsten_472.py`.
- Live-API-delen (`test_api_*` med `_server_up()`-skip) ger stark end-to-end-signal men hoppar utan lokal server. Ta med dem som opt-in i fas B i stallet for att forlita sig pa `_SKIP`.
- Ingen deploy behovs (ingen produktionskod har andrats).
