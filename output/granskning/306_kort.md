# Kort granskning session 306

## COMMITS
bd3e063 feat(session306): Python 3.9 till 3.12 i Dockerfile (python:3.12-slim)

## FALLNA KOMMANDON
- 2026-10-28T08:52:01Z exit=1 which python3.11
- 2026-10-28T08:52:06Z exit=1 brew list --versions python@3.11
- 2026-10-28T08:52:12Z exit=127 docker --version
- 2026-10-28T09:03:06Z exit=1 venv/bin/python3 -c from fastapi.testclient import TestClient\; print\(\'ok\'\)
- 2026-10-28T09:03:24Z exit=1 venv/bin/python3 -m pytest tests/test_pilotkod_285.py -q
- 2026-10-28T09:43:07Z exit=1 ls /tmp/venv312_306
- 2026-10-28T09:43:19Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-28T09:02:34Z  12 skipped (hel svit)
- 2026-10-28T09:12:20Z  13 skipped (hel svit)
- 2026-10-28T09:26:22Z  6 skipped (hel svit)
- 2026-10-28T09:40:10Z  2779 passed, 5 skipped, 50 warnings in 710.58s (0:11:50)
- 2026-10-28T09:40:33Z  2779 passed, 5 skipped, 50 warnings in 710.58s (0:11:50)
- 2026-10-28T09:40:34Z  6 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_dockerfile_python_306.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YC — baslinje och inventering
## YD — byte och provning
## YE — tester och avslut

## FORSLAG
- Lägg till `httpx`, `pdfplumber`, `pymupdf`, `playwright` i `requirements-dev.txt` så att framtida 3.12-provning kan köra sviten utan separat installation. Nytta: deploy-kontroller mot nya Python-versioner går snabbare och tydligare. Risk: liten — Docker-bilden byggs på `requirements.txt`, inte `requirements-dev.txt`.
- Deployspecen för 306 måste räkna med att bygget på servern tar längre tid (ny basbild + alla GDAL-paket cachas inte). Återställning till föregående HEAD (`3394de4`) bygger 3.9-bilden på nytt — ingen rollback-genväg finns utan tag/image-cache. Förslag: tagga nuvarande 3.9-image lokalt på servern innan bygget startar (`docker tag startklart_web:latest startklart_web:3.9-pre306`), så rollback blir en `docker tag`-operation istället för ett nytt bygge.
- `tests/test_k_sh_proj_data.py` antar att pytest-processen och `k.sh python3` använder samma Python. Testet går grönt i dagens standardmiljö (båda är systemets 3.14) men faller så fort någon kör sviten under annan Python. Förslag: komplettera testet med att läsa pyogrio-vägen från samma `python3` som `k.sh` använder (via subprocess), inte från pytest-processens egen import — rapporteras bara, rättas ej denna session.
HEAD lokalt: `bd3e06328fc731f49ce093c5be402c9fe6740673`
origin/main: `bd3e06328fc731f49ce093c5be402c9fe6740673`
VPS: ej kontrollerad.
