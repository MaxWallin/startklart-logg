# Kort granskning session 153

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-15T12:40:59Z exit=2 bash scripts/baslinje.py
- 2026-10-15T12:53:03Z exit=1 grep -v grep
- 2026-10-15T12:53:07Z exit=1 ps -o pid\,etime\,cmd -p 91249
- 2026-10-15T12:54:22Z exit=1 python3 -c import pytest_randomly
- 2026-10-15T12:54:23Z exit=2 grep -r randomly\\\|pytest-randomly pyproject.toml setup.py
- 2026-10-15T12:57:03Z exit=1 grep -n function eldWizStep\\\|_eldFasadStegKrav static/js/eldstad.js
- 2026-10-15T12:57:06Z exit=1 grep -n eldWizStep \*= static/js/eldstad.js
- 2026-10-15T12:58:24Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py -q -p no:randomly
- 2026-10-15T13:04:07Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_atgard_klick_vasentlig_andring tests/test_frontend_e
- 2026-10-15T13:06:35Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_atgard_klick_vasentlig_andring tests/test_frontend_e
- 2026-10-15T13:07:25Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_atgard_klick_vasentlig_andring tests/test_frontend_e
- 2026-10-15T13:08:13Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_rokror_klick_130_sedan_150 tests/test_frontend_eldst
- 2026-10-15T13:10:36Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_antal_van_klick_2_sedan_tillbaka tests/test_frontend
- 2026-10-15T13:11:23Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_antal_van_klick_2_sedan_tillbaka tests/test_frontend
- 2026-10-15T13:14:47Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_antal_van_klick_2_sedan_tillbaka tests/test_frontend
- 2026-10-15T13:17:25Z exit=1 python3 -c import pytest_xdist
- 2026-10-15T13:52:49Z exit=141 git log --oneline -- static/js/eldstad.js
- 2026-10-15T15:07:00Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log
- 2026-10-15T15:07:09Z exit=1 lsof -i :8000
- 2026-10-15T15:10:29Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-15T12:54:22Z  1 skipped (hel svit)
- 2026-10-15T12:54:29Z  1 skipped (hel svit)
- 2026-10-15T14:11:49Z  2139 passed, 1 skipped, 54 warnings in 756.27s (0:12:36)
- 2026-10-15T14:19:06Z  2139 passed, 1 skipped, 54 warnings in 756.27s (0:12:36)
- 2026-10-15T14:35:01Z  2139 passed, 1 skipped, 54 warnings in 752.54s (0:12:32)
- 2026-10-15T14:35:34Z  2139 passed, 1 skipped, 54 warnings in 752.54s (0:12:32)
- 2026-10-15T14:49:41Z  2139 passed, 1 skipped, 54 warnings in 749.59s (0:12:29)
- 2026-10-15T14:52:45Z  2139 passed, 1 skipped, 54 warnings in 749.59s (0:12:29)
- 2026-10-15T15:03:43Z  2139 passed, 1 skipped, 54 warnings in 754.00s (0:12:34)
- 2026-10-15T15:06:47Z  2139 passed, 1 skipped, 54 warnings in 754.00s (0:12:34)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AS1 — baslinje
Status: OK
## AS2 — återskapa
Status: OK
## AS3 — hitta orsaken
Status: OK
## AS4 — rätta
Status: OK
## AS5 — dokument och avslut
Status: OK

## FORSLAG
1. Lägg till en autouse-fixture i `tests/conftest.py` som rensar `startklart.routes.eldstad._etjanst_mapp_cache` efter varje test. Nytta: ingen framtida testfil kan läcka cachen. Risk: minimal — cachen fylls på nytt vid behov.
2. Add en TTL-gräns på `_etjanst_mapp_cache` eller `functools.lru_cache(maxsize=N)` istället för en global dict. Nytta: tydligare semantik, mindre risk för läckor. Risk: kan påverka cold-start-prestanda.
3. Lägg in en liten FastAPI-middleware som loggar `request duration` för `/api/generate/eldstad` lokalt (bakom miljöflagga). Nytta: enkelt att se om server-tiden kryper över 15 s under last. Risk: ingen vid flagga av; produktion opåverkat.
HEAD lokalt: `dc31a13 docs: uppdatera CLAUDE.md och STATUS.md`
origin/main: `dc31a13 docs: uppdatera CLAUDE.md och STATUS.md`
VPS: oförändrad — commit `806185e` (session 148) kör sedan 2026-10-15 med `KUNDFLODE=1`. Session 153 deployas inte (ingen produktionspåverkan; fix i tests/).
