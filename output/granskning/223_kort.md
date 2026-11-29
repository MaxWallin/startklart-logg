# Kort granskning session 223

## COMMITS
c80c623 feat(session223): rivningsflodet - bara pilotkommuner, forvalt Nej, stavning

## FALLNA KOMMANDON
- 2026-10-20T14:06:32Z exit=1 ls -la /Users/max/StartKlart/static/js/rivning.js /Users/max/StartKlart/startklart/rules/rivningsplan.py
- 2026-10-20T14:10:06Z exit=1 python3 -m pytest tests/test_rivning_pilot_223.py tests/test_rivning_fasad_foto.py -v
- 2026-10-20T14:11:00Z exit=1 python3 -m pytest tests/test_rivning_default_223.py -v
- 2026-10-20T14:13:18Z exit=1 python3 -m pytest tests/test_rivning_stavning_223.py tests/test_rivning_pilot_223.py tests/test_rivning_default_223.py t
- 2026-10-20T14:17:53Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py tests
- 2026-10-20T14:18:28Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py tests
- 2026-10-20T14:30:29Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py tests
- 2026-10-20T14:37:47Z exit=1 python3 -m pytest tests/test_fixa_jotul_modellnamn.py tests/test_forvarm_179.py tests/test_foton_validering.py tests/tes
- 2026-10-20T14:45:28Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py tests
- 2026-10-20T14:46:29Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py tests
- 2026-10-20T14:47:29Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_block_optional.py tests/test_e2e_prod_flygbild.py tests
- 2026-10-20T14:47:42Z exit=1 python3 -m pytest tests/test_e2e_prod_194.py tests/test_e2e_prod_kommun.py -v
- 2026-10-20T14:48:28Z exit=1 python3 -c import playwright.sync_api\; import sys\; sys.exit\(__import__\(\'pytest\'\).main\(sys.argv\[1:\]\)\) tests/t
- 2026-10-20T14:58:39Z exit=1 python3 -c import playwright.sync_api\; import sys\; sys.exit\(__import__\(\'pytest\'\).main\(sys.argv\[1:\]\)\) tests/t
- 2026-10-20T15:02:54Z exit=1 python3 -c import playwright.sync_api\; import sys\; sys.exit\(__import__\(\'pytest\'\).main\(sys.argv\[1:\]\)\) tests/t
- 2026-10-20T15:12:13Z exit=2 python3 -c import playwright.sync_api\; import sys\; sys.exit\(__import__\(\'pytest\'\).main\(sys.argv\[1:\]\)\) tests/t
- 2026-10-20T15:12:25Z exit=2 python3 -c import playwright.sync_api\; import sys\; sys.exit\(__import__\(\'pytest\'\).main\(sys.argv\[1:\]\)\) tests/t
- 2026-10-20T15:13:17Z exit=1 python3 -c import os\; os.environ.setdefault\(\'DATABASE_URL\'\, \'postgresql://x@localhost/x\'\)\; import startklart.db
- 2026-10-20T15:19:08Z exit=1 python3 -c import os\; os.environ.setdefault\(\'DATABASE_URL\'\, \'postgresql://x@localhost/x\'\)\; import startklart.db
- 2026-10-20T15:25:56Z exit=1 python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen tests/test_rokror_forifyllni
- 2026-10-20T15:28:00Z exit=1 python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
- 2026-10-20T15:29:17Z exit=1 python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
- 2026-10-20T15:32:51Z exit=1 python3 -c import os\; os.environ\[\'STORAGE_BACKEND\'\]=\'local\'\; import startklart.db\, startklart.storage\; import 
- 2026-10-20T15:42:02Z exit=1 lsof -i :8000
- 2026-10-20T15:45:49Z exit=1 python3 -m pytest tests/test_docs_storlek.py -v
- 2026-10-20T15:47:12Z exit=1 python3 -m pytest tests/test_docs_storlek.py -v

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_rivning_pilot_223.py (ny)
- Write tests/test_rivning_default_223.py (ny)
- Write tests/test_rivning_stavning_223.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LF — baslinje
## LG — bara pilotkommunerna
## LH — Nej som standard
## LI — stavning
## LJ — avslut
AVVIKELSE: 6 instabila tester (Playwright-flaky, samma mönster som 116/209/211/212/214/216/217/218/219). Alla passerar enskilt → instabilt.

## FORSLAG
1. Lägg till `scripts/kor_svit.py` som pre-importerar `playwright.sync_api` + `startklart.db` + `startklart.storage` innan `pytest.main()` så att 6-dels-splitten blir stabil. Idag stubbar `test_e2e_prod_194.py` bort playwright för hela batchen i färsk interpreter om ingen tidigare test har importerat det.
2. `test_knapp_efter_utskick::test_andrad_kundinfo_aktiverar_knappen` (`wait_until='networkidle'`) behöver fortfarande serverrestart för att gå igenom — flaky i 9+ sessioner; byt till `'load'` + explicit `wait_for_function`.
3. Städa ospårade `scripts/kontroll_rokror_213.py` — rapporterad sedan session 214 utan åtgärd (session 222 upprepade samma förslag).
