# Granskning session 282

Bas: a9f5b4a
Logg: /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 5cf144360a92b58cb27a2f0e804fe1959c81994e

Commits sedan a9f5b4a:
```
5cf1443 feat(session282): forifyll 150 mm for 48 Contura med klartext + Justera
```

Diff --stat a9f5b4a..HEAD:
```
 STATUS.md                             |  25 +--
 docs/status_arkiv.md                  |  13 ++
 startklart/routes/produkter.py        |   3 +
 static/js/eldstad.js                  |  20 +-
 tests/test_rokror_forifyllning_211.py |   2 +-
 tests/test_rokror_stos150_282.py      | 392 ++++++++++++++++++++++++++++++++++
 tests/test_stosledtext_219.py         |   2 +-
 7 files changed, 436 insertions(+), 21 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_rokror_stos150_282.py
```

## FALLNA KOMMANDON
- 2026-10-26T06:29:40Z  exit=2
  cmd: grep -rn flaggor scripts/skorda_anvisningar.py scripts/importera_anvisningar.py
  sista: grep: scripts/importera_anvisningar.py: No such file or directory
- 2026-10-26T06:31:04Z  exit=1
  cmd: python3 -c $'\nimport os\nos.environ[\'PGCONNECT_TIMEOUT\']=\'10\'\nfrom startklart.db import query\nrows = query("SELECT varumarke,modell,specs->\'flaggor\' as flaggor, specs->\'rokror_diameter_mm\' as rok FROM produkt WHERE varumarke=\'Contura\' AND specs->\'flaggor\' @> \'[\\"endast_ytterdiameter
  sista: PythonFinalizationError: cannot join thread at interpreter shutdown
- 2026-10-26T06:36:21Z  exit=2
  cmd: grep -rn \'rokror\'\\\|rokror.\*mm\\\|rokr\\\\u00f6r data/byggr/0162.json
  sista: grep: data/byggr/0162.json: No such file or directory
- 2026-10-26T06:36:24Z  exit=1
  cmd: ls data/byggr/
  sista: ls: data/byggr/: No such file or directory
- 2026-10-26T06:47:26Z  exit=1
  cmd: python3 -m pytest tests/test_rokror_forifyllning_211.py tests/test_stosledtext_219.py tests/test_max_justeringar_273.py tests/test_frontend_eldstad_behavior.py -v
  sista: ============= 11 failed, 43 passed, 1 warning in 141.71s (0:02:21) =============
- 2026-10-26T06:50:23Z  exit=1
  cmd: python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext -v
  sista: =================== 2 failed, 1 passed, 1 warning in 40.27s ====================
- 2026-10-26T06:54:01Z  exit=1
  cmd: python3 -c $'\nfrom playwright.sync_api import sync_playwright\nimport os, json\n\ndef jr(route, body):\n    route.fulfill(status=200, content_type=\'application/json\', body=body)\n\ndef mock(ctx):\n    ctx.route(\'**/api/mejl/status\', lambda r: jr(r, json.dumps({\'aktiv\': False, \'kundflode\': T
  sista:   - navigating to "http://localhost:8000/", waiting until "networkidle"
- 2026-10-26T06:54:51Z  exit=1
  cmd: python3 scripts/chrome_preflight.py
  sista: ModuleNotFoundError: No module named 'scripts'
- 2026-10-26T07:40:18Z  exit=1
  cmd: lsof -i :8000
  sista: 

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: grep -rn flaggor scripts/skorda_anvisningar.py scripts/importera_anvisningar.py
- 1 korningar, 1 fallna: python3 -c $'\nimport os\nos.environ[\'PGCONNECT_TIMEOUT\']=\'10\'\nfrom startklart.db import query\nrows = query("SELECT varumarke,modell,specs->\'flaggor\' as flaggor, specs->\'rokror_diameter_mm\' as rok FROM produkt WHERE varumarke=\'Contura\' AND specs->\'flaggor\' @> \'[\\"endast_ytterdiameter
- 1 korningar, 1 fallna: grep -rn \'rokror\'\\\|rokror.\*mm\\\|rokr\\\\u00f6r data/byggr/0162.json
- 1 korningar, 1 fallna: ls data/byggr/
- 2 korningar, 1 fallna: python3 -m pytest tests/test_rokror_forifyllning_211.py tests/test_stosledtext_219.py tests/test_max_justeringar_273.py tests/test_frontend_eldstad_behavior.py -v
- 1 korningar, 1 fallna: python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext -v
- 1 korningar, 1 fallna: python3 -c $'\nfrom playwright.sync_api import sync_playwright\nimport os, json\n\ndef jr(route, body):\n    route.fulfill(status=200, content_type=\'application/json\', body=body)\n\ndef mock(ctx):\n    ctx.route(\'**/api/mejl/status\', lambda r: jr(r, json.dumps({\'aktiv\': False, \'kundflode\': T
- 1 korningar, 1 fallna: python3 scripts/chrome_preflight.py
- 1 korningar, 1 fallna: lsof -i :8000

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-10-26T07:30:03Z  2666 passed, 5 skipped, 57 warnings in 1931.25s (0:32:11)
- 2026-10-26T07:40:08Z  2666 passed, 5 skipped, 57 warnings in 1931.25s (0:32:11)

## SKIPPADE
- 2026-10-26T07:30:03Z  5 skipped (hel svit)
- 2026-10-26T07:40:08Z  5 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTER SOM ERSATTER NAGOT
- tests/test_rokror_forifyllning_211.py: .fulfill(=1, patch(=3
- tests/test_rokror_stos150_282.py: .fulfill(=1, MagicMock=1, patch(=20
- tests/test_stosledtext_219.py: .fulfill(=1

## KORMAPPAR
(inga)
