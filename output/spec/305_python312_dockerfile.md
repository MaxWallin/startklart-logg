# Session 305 — Python 3.9 -> 3.12 i Dockerfile (python:3.12-slim). Ingen deploy.

Max 2026-10-28 (Godkanns): byt basbilden fran python:3.9-slim (utan sakerhetsstod sedan okt 2025) till python:3.12-slim; med i dagens samlade deploy ca 17 (egen deployspec, inte denna session).

Las om den har filen efter varje kontextsammanfattning. Rapportera under XZ, YA, YB, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den), med detta: dagtid direkt pa main. Hela sviten med bash scripts/svit.sh 305 via nohup + disown och sleep 500 + tail (run_in_background ar sparrat). Ingen deploy, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test andras, tas bort eller skippas. Produktkod andras bara om den inte fungerar under 3.12 (redovisa varje rad). requirements.txt far fa versionsgranser bara om en installation under 3.12 annars misslyckas (redovisa).

## XZ — baslinje och inventering
Krav output/ko/304/KLAR eller AVBRUTEN (annars STOPP). git switch main, git pull --ff-only, HEAD = origin/main. Baslinje enligt CLAUDE.md. Visa: python3 --version i projektets venv, vilka python3.12/python3.11 som finns pa Macen (which, brew list --versions python@3.12), docker --version (finns det inte: skriv det). Sok i startklart/ scripts/ tests/ efter sadant som tagits bort i 3.10-3.12: distutils, imp, asynchat, asyncore, smtpd, collections.Mapping/Iterable/Callable (utan .abc), datetime.utcnow (bara varning), pkg_resources, inspect.getargspec, unittest assertEquals/assertRegexpMatches. Lista traffar.
Nyckelord: BASLINJE.

## YA — byte och provning
1. Dockerfile: bara raden FROM python:3.9-slim -> FROM python:3.12-slim. Inget annat i Dockerfile.
2. Finns python3.12 pa Macen (annars installera med brew install python@3.12): skapa en separat venv /tmp/venv312_305 (inte projektets venv), pip install -r requirements.txt och requirements-dev.txt, visa pip-versionerna for geopandas, fiona, shapely, rasterio, pyproj, numpy, fastapi, uvicorn, psycopg. Kor hela sviten under 3.12 med samma kommando som scripts/svit.sh men med den venvens python (skriv till /tmp/svit_305_312.log). Jamfor med en svit i projektets ordinarie venv (bash scripts/svit.sh 305). Samma antal passed/skipped och 0 fel i bada = OK. Skillnad: redovisa varje test, rattas bara om felet ligger i 3.12-kompatibilitet i produktkod (inte i testet).
3. Finns docker pa Macen: docker build -t startklart305 . och docker run --rm startklart305 python3 -c 'import startklart.server' (visa utdata). Finns inte docker: skriv 'docker saknas, bilden byggs forst pa servern i deployen' (AVVIKELSE inte, bara notering).
Nyckelord: python:3.12-slim.

## YB — tester och avslut
Nytt test tests/test_dockerfile_python_305.py: Dockerfile borjar med FROM python:3.12-slim. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 305 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 305)'), under 20000 byte, test_docs_storlek passerar. Push main. Ta bort /tmp/venv312_305. spegla_docs.py. Servern stoppad. granska.py --session 305 --bas <HEAD fran XZ> sist; rapporten aven till output/korningar/305/rapport.md. Under Forslag: vad deployspecen maste kontrollera (bygge pa servern tar langre tid, aterstallning till forra HEAD bygger 3.9-bilden igen). VPS: ej kontrollerad. Skriv ordet granska.
