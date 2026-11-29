# Kort granskning session 598

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-22T15:25:46Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN
- 2026-11-22T15:25:49Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN
- 2026-11-22T15:25:52Z exit=1 pgrep -lf svit.sh
- 2026-11-22T15:25:56Z exit=1 ls -la /tmp/svit_598.log

## SVITEN
- 2026-11-22T15:56:30Z  4041 passed, 9 skipped, 51 warnings in 1560.38s (0:26:00)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ARR — forkontroll
Status: **STOPP** (fail i test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator, inte test_etiketter_overlapp_362). Nyckelord: passed.
## ARS — deploy
## ART — kontroll efter deploy
## ARU — dokumenten
## ARV — avslut

## FORSLAG
- Failet i `test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator` ser flakigt ut: testet vantar till `window._fvResp[-1].meta.nvi_fall` ar en number och sedan 300 ms, men reglagets rad-text ("Beraknas nar eldstaden ar placerad.") tyder pa att eldstaden annu inte registrerats som placerad nar tillstandet lastes. Antingen behovs en explicit `wait_for_function` pa `rad_text` innehaller `taktackningen` (idempotent), eller pa tillstandet aktivt_steg != "eldp4f".
- 593 avbrots av `test_frontend_kontrakt.py::test_alle_eldstad_params_i_js`, vilket 597 ratte till. Session 598 avbryts av ett helt annat test (Playwright-timing). Mellanaste gangen vi kor sviten faller den pa en ny testfil. Varder att skarpa STOPP-regeln i spec till "failed == 0 ELLER (failed == 1 och namn == test_etiketter_overlapp_362)" sa att tolkningen inte behover goras i rapporten, och att omkorning bara ar tillaten for test_etiketter_overlapp_362 (2 ggr).
- Playwright-testet var skippat (`@_SKIP`) i vissa miljoer men inte denna. Overvag att markera dem `@pytest.mark.flaky(reruns=2)` eller att flytta Playwright-tester till en egen fas dar reruns ar tillatna.
