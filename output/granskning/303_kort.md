# Kort granskning session 303

## COMMITS
3ad79b2 feat(session303): testsviten parallellt med pytest-xdist

## FALLNA KOMMANDON
- 2026-10-27T21:52:13Z exit=1 cat pytest.ini pyproject.toml setup.cfg
- 2026-10-27T21:52:16Z exit=1 python3 -c import pytest_xdist\; print\(pytest_xdist.__version__\)
- 2026-10-27T22:35:37Z exit=1 pip3 install pytest-xdist
- 2026-10-27T22:35:42Z exit=1 pip3 install --user pytest-xdist
- 2026-10-27T22:35:50Z exit=1 python3 -c import pytest_xdist\; print\(pytest_xdist.__version__\)
- 2026-10-27T22:35:57Z exit=1 ls /Users/max/Library/Python/3.14/lib/python/site-packages/pytest_xdist
- 2026-10-27T22:36:05Z exit=1 bash -c PYTHONPATH=/Users/max/Library/Python/3.14/lib/python/site-packages python3 -c \'import pytest_xdist\; print\(pyt
- 2026-10-27T22:37:04Z exit=1 ls requirements-dev.txt requirements_dev.txt
- 2026-10-27T22:51:34Z exit=1 ls output/spec/245_ko_sparrar_specmall.md output/spec/252_specmall_regler_baslinje.md docs/ref/\*mall\*
- 2026-10-27T22:54:46Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-27T22:35:02Z  2778 passed, 5 skipped, 57 warnings in 2471.18s (0:41:11)
- 2026-10-27T22:51:03Z  2779 passed, 5 skipped, 50 warnings in 725.55s (0:12:05)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_svit_parallell_303.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XR — baslinje och matning
Status: OK. Nyckelord: BASLINJE.
## XS — parallellisering
Status: OK. Nyckelord: xdist.
## XT — tester och avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. Kor sviten med `--dist=loadgroup` + markern `xdist_group` for tester som delar den lokala servern pa port 8000. Just nu kor 52 testfiler parallellt mot samma server; en nyare pytest-xdist-version eller en server-per-worker-fixtur kunde isolera dem — nytta: ytterligare snabbhet, risk: krav pa att varje worker startar egen uvicorn vilket drar RAM.
2. Lagg till `-n auto` i en env-variabel i CI eller ett alias i scripts/svit.sh — nytta: anpassar sig till antal karnor i olika miljoer, risk: `auto` kan kora fler worker an RAM racker till (16 Playwright-processer blir tungt).
3. Byt till `.venv/bin/python3` som default i `scripts/k.sh` (projekt-isolerad Python) — nytta: inga `--break-system-packages` igen; risk: krav pa att alla sessioner aktiverar venvet forst (byt till en wrapper som gor det automatiskt).
HEAD lokalt 3ad79b240739da5786deeed4ffe82dc65f371d9d / origin 3ad79b240739da5786deeed4ffe82dc65f371d9d / VPS ej kontrollerad.
