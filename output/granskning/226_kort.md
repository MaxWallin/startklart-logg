# Kort granskning session 226

## COMMITS
97ce99a docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-20T17:19:01Z exit=1 ls output/ko/219/KLAR output/ko/221/KLAR
- 2026-10-20T17:21:41Z exit=1 ls output/e2e_104_prod_fem
- 2026-10-20T17:56:48Z exit=1 tail -3 output/korningar/226/pytest.log
- 2026-10-20T18:00:34Z exit=1 python3 -m pytest tests/test_mejl_ui.py::test_ui_a_mejl_sec_dold_nar_aktiv_false tests/test_mejl_ui.py::test_ui_d_forhan
- 2026-10-20T18:03:38Z exit=1 python3 -m pytest tests/test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva tests/test_steg3_nara_yttervagg.
- 2026-10-20T18:17:21Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:17:52Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:19:33Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:20:18Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:21:10Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:22:17Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:23:09Z exit=1 python3 scripts/extra_lt_226.py
- 2026-10-20T18:37:45Z exit=1 ps -p 55985
- 2026-10-20T18:37:49Z exit=1 ps -p 55985
- 2026-10-20T18:38:24Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-20T17:56:48Z  1 skipped (hel svit)
- 2026-10-20T18:07:37Z  1 skipped (hel svit)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LR — förkontroll
AVVIKELSE: 13 Playwright-flaky (TimeoutError 30000ms på Page.goto, samma mönster som 116/209/211-225). Alla 13 passerar enskilt. Nyckelord: passed. Status: OK.
## LS — deploy
## LT — kontroll i fem kommuner
## LU — montörsflödet stängt
## LV — dokumenten
## LW — avslut

## FORSLAG
1. Städa ospårade `scripts/kontroll_rokror_213.py` — rapporterad sedan session 214 utan åtgärd (upprepat från 220, 222, 223, 224, 225).
2. Lägg till `scripts/kor_svit.py` som pre-importerar `playwright.sync_api` + `startklart.db/storage` innan `pytest.main()` så att sviten blir stabil (upprepat från 223, 225).
3. `test_knapp_efter_utskick::test_andrad_kundinfo_aktiverar_knappen` (`wait_until='networkidle'`) flaky i 10+ sessioner — byt till `'load'` + explicit `wait_for_function`.
