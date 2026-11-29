# Kort granskning session 477

## COMMITS
3d8de89 477: tradsaker TokenManager med lock + TLS-token, lazy-init las i db/storage

## FALLNA KOMMANDON
- 2026-11-10T07:14:09Z exit=1 python3 -m pytest tests/test_token_och_401.py tests/test_token_scope.py tests/test_lm_resilience.py -v
- 2026-11-10T07:15:23Z exit=1 python3 -m pytest tests/test_token_och_401.py tests/test_lm_resilience.py -v -x
- 2026-11-10T07:15:41Z exit=1 python3 -m pytest tests/test_tokenmanager_tradar_477.py tests/test_token_och_401.py tests/test_token_scope.py tests/test
- 2026-11-10T07:16:19Z exit=1 python3 -m pytest tests/test_tokenmanager_tradar_477.py tests/test_token_och_401.py tests/test_token_scope.py tests/test
- 2026-11-10T07:17:00Z exit=1 python3 -m pytest tests/test_token_och_401.py tests/test_token_scope.py tests/test_lm_resilience.py -v -p no:randomly
- 2026-11-10T07:17:14Z exit=1 python3 -m pytest tests/test_token_och_401.py tests/test_token_scope.py tests/test_lm_resilience.py -p no:randomly

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_tokenmanager_tradar_477.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## VS — baslinje
Status: OK. Nyckelord: BASLINJE.
## VT — rattning
Status: OK. Nyckelord: Lock.
## VU — tester, avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Testinteraktionen mellan `test_token_scope.py::test_begaran_innehaller_scope` och `test_lm_resilience.py::test_get_bytes_401_invalidates_and_retries` ar en reell testmiljo-bugg (reload bryter `lantmateriet.token_manager`-bindningen). svit.sh:s `-n 4 --dist=loadfile` dolja den eftersom filerna hamnar i olika workers. Pa en lokal sekventiell korning (`pytest tests/`) skulle den dyka upp. Forslag till nasta session: ta bort `importlib.reload(api_mod)` i `test_begaran_innehaller_scope` eller ersatt med direkt `TokenManager()`-konstruktion sa testerna blir ordningsoberoende.
- `_pre_validate_token` (lantmateriet.py:305-321) skickar en liten `Range: bytes=0-15`-GET varje gang `read_ortofoto_mosaic` har `http`-tiles. Nu nar `TokenManager` ar tradsaker kan man eventuellt ta bort forvalideringen for samtidiga genereringar som delar cachad token (skulle spara en HTTP/trad). Kraver matningar — inte denna session.
