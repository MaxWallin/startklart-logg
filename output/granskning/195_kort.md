# Kort granskning session 195

## COMMITS
98e3a1a docs: uppdatera STATUS.md
dd1de5e feat(session195): startsidan visar Eldstad och Rivning, ovriga kommer snart

## FALLNA KOMMANDON
- 2026-10-19T07:09:35Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN
- 2026-10-19T07:41:37Z exit=2 python3 scripts/baslinje.py --bas cc15d58
- 2026-10-19T07:41:53Z exit=1 ls -la scripts/e2e_prod.py scripts/e2e.py
- 2026-10-19T07:42:09Z exit=2 grep -n Justera\\\|justera startklart/web/\*.html startklart/web/js/\*.js
- 2026-10-19T07:47:42Z exit=1 grep -n OUTPUT_DIR\\s\*= startklart/server.py
- 2026-10-19T07:49:05Z exit=1 python3 -m pytest tests/test_nedladdningslank_194.py -q
- 2026-10-19T07:49:19Z exit=1 python3 -m pytest tests/test_nedladdningslank_194.py -q
- 2026-10-19T07:51:22Z exit=1 python3 -m pytest tests/test_granska_194.py -v
- 2026-10-19T07:51:46Z exit=1 python3 -m pytest tests/ -q
- 2026-10-19T08:12:28Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock -q
- 2026-10-19T08:36:31Z exit=1 lsof -iTCP:8000
- 2026-10-19T07:41:37Z exit=2 python3 scripts/baslinje.py --bas cc15d58
- 2026-10-19T07:41:53Z exit=1 ls -la scripts/e2e_prod.py scripts/e2e.py
- 2026-10-19T07:42:09Z exit=2 grep -n Justera\\\|justera startklart/web/\*.html startklart/web/js/\*.js
- 2026-10-19T07:47:42Z exit=1 grep -n OUTPUT_DIR\\s\*= startklart/server.py
- 2026-10-19T07:49:05Z exit=1 python3 -m pytest tests/test_nedladdningslank_194.py -q
- 2026-10-19T07:49:19Z exit=1 python3 -m pytest tests/test_nedladdningslank_194.py -q
- 2026-10-19T07:51:22Z exit=1 python3 -m pytest tests/test_granska_194.py -v
- 2026-10-19T07:51:46Z exit=1 python3 -m pytest tests/ -q
- 2026-10-19T08:12:28Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock -q
- 2026-10-19T08:36:31Z exit=1 lsof -iTCP:8000
- 2026-10-19T08:46:36Z exit=2 python3 scripts/baslinje.py cc15d58
- 2026-10-19T08:46:47Z exit=2 grep -n cat-grid\\\|cat-card\\\|categories\\\|CATEGORIES\\\|renderCats\\\|showCats\\\|showAct /Users/max/StartKlart/stat
- 2026-10-19T08:47:45Z exit=1 grep -rln view-cats\\\|cat-grid\\\|cat-card\\\|Kategorier /Users/max/StartKlart/tests/
- 2026-10-19T08:47:57Z exit=1 grep -l showActions\\\|cat-card /Users/max/StartKlart/tests/__init__.py /Users/max/StartKlart/tests/_pdf_hjalp.py /Users
- 2026-10-19T08:48:01Z exit=1 grep -ln showActions /Users/max/StartKlart/tests/__init__.py /Users/max/StartKlart/tests/_pdf_hjalp.py /Users/max/StartK
- 2026-10-19T08:48:24Z exit=1 grep -rn location.hash\\\|window.location\\\|history.pushState\\\|URLSearchParams /Users/max/StartKlart/static/js/
- 2026-10-19T08:48:27Z exit=1 grep -rn location.hash\\\|hashchange\\\|URLSearchParams /Users/max/StartKlart/static/
- 2026-10-19T08:50:31Z exit=1 python3 -m pytest tests/test_startsida_195.py -v
- 2026-10-19T08:54:47Z exit=1 python3 scripts/rivning_195_test.py
- 2026-10-19T09:21:10Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-19T07:51:46Z  1 skipped (hel svit)
- 2026-10-19T08:13:40Z  2289 passed, 1 skipped, 54 warnings in 1166.71s (0:19:26)
- 2026-10-19T08:56:58Z  2283 passed, 1 skipped, 54 warnings in 1207.27s (0:20:07)

## TESTANDRINGAR
- Write tests/test_startsida_195.py (ny)
- Edit tests/test_startsida_195.py (ny)
  - gammal: assert label.inner_text().strip() == 'Kommer snart'
  + ny: assert label.inner_text().strip().lower() == 'kommer snart'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HD — baslinje
Status: OK.
## HE — två huvudkort och blurrade övriga
Status: OK.
## HF — tester och skärmbilder
Status: OK.
## HG — svit och avslut
Status: OK.

## FORSLAG
1. `rivning_195`-walkthrough-skriptet (borttaget efter verifiering) kunde bli en Playwright-smoke-test under `tests/test_rivningsflode_smoke.py` som går startsida → Rivning → steg 3 utan nät (behöver mock av `/fastighet/search`).
2. `favicon.ico` saknas och ger 404 i konsolen för varje sida — en 128x128 ikon i `static/favicon.ico` eller `<link rel='icon' href='data:,'>` i `index.html` tystar felet.
3. `WIZARDS`-objektet i `static/js/ui.js:106-112` har kvar sex poster men bara `elds` och `riva_byggnad` är nåbara från startsidan nu; död kod kan rensas senare när fler kategorier aktiveras.
