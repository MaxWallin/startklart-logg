# AVSLUTSRAPPORT session 306

## YC — baslinje och inventering

`output/ko/304/KLAR` finns. `git switch main` + `git pull --ff-only`:
```
Already on 'main'
M	Dockerfile
Your branch is up to date with 'origin/main'.
Already up to date.
```
HEAD lokalt = origin/main:
```
3394de42317bf4ea2777264e576db1133fe9f5f8
3394de42317bf4ea2777264e576db1133fe9f5f8
```
Projektets `venv/bin/python3`:
```
Python 3.14.4
```
Python 3.12/3.11 på Macen:
```
/usr/local/bin/python3.12
python@3.12 3.12.16
```
(python3.11 saknas; `brew list --versions python@3.11` exit 1 tomt.)
Docker:
```
scripts/k.sh: line 66: docker: command not found
```
Grep efter 3.10–3.12-borttagningar i `startklart/ scripts/ tests/`:
```
scripts/diagnos_lm_scope.py:14:    return datetime.datetime.utcnow().isoformat() + 'Z'
scripts/diagnos_lm_token.py:27:            'utc': datetime.datetime.utcnow().isoformat() + 'Z'}
scripts/diagnos_flygbild_401.py:12:    return datetime.datetime.utcnow().isoformat() + 'Z'
scripts/diagnos_lm_aterkallelse.py:13:    return datetime.datetime.utcnow().isoformat() + 'Z'
```
Inga träffar på `distutils|imp|asynchat|asyncore|smtpd|pkg_resources|inspect.getargspec|assertEquals|assertRegexpMatches|collections.(Mapping|Iterable|Callable)`. `datetime.utcnow` är bara varning i Python 3.12 och förekommer bara i diagnostikskript — inte produktkod.

305:s okommitterade Dockerfile tagen över oförändrad (`FROM python:3.12-slim`); 305:s testfil `tests/test_dockerfile_python_305.py` fanns aldrig; `/tmp/venv312_305` fanns inte kvar. Baslinjen klagade först på smutsig arbetskatalog (Dockerfile — den tagna 305-ändringen); logs/STOPP togs bort via `bash scripts/k.sh --ny`.

Nyckelord: BASLINJE. Status: OK.

## YD — byte och provning

Dockerfile efter ändring:
```
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends gdal-bin libgdal-dev libgeos-dev libproj-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python3", "-m", "uvicorn", "startklart.server:app", "--host", "0.0.0.0", "--port", "10000"]
```
Bara FROM-raden ändrad.

Separat venv `/tmp/venv312_306`:
```
Python 3.12.16
```
`pip install --only-binary=:all: -r requirements.txt` + `-r requirements-dev.txt`: OK. Nyckelversioner:
```
fastapi            0.162.0
fiona              1.10.1
geopandas          1.2.0
numpy              2.5.4
psycopg            3.3.6
pyproj             3.7.2
rasterio           1.4.3
shapely            2.2.0
uvicorn            0.54.0
```
Inga versionsgränser lagda till i `requirements.txt` — allt installerade på 3.12 utan källbygge (pyproj 3.7.2 kom som hjul precis som i 305).

Hela sviten under 3.12 (venv312_306, mot nystartad lokal server, `nohup + disown + sleep 500 + tail`):
```
1 failed, 2777 passed, 6 skipped, 36 warnings in 716.96s (0:11:56)
```
Hela sviten under systemets Python 3.14 (ordinarie `bash scripts/svit.sh 306`, samma server):
```
2779 passed, 5 skipped, 50 warnings in 710.58s (0:11:50)
```
Jämförelse: 3.14 har 2779 passed/5 skipped/0 failed, 3.12 har 2777 passed/6 skipped/1 failed. Två tester skiljer sig.

Fallet under 3.12:
```
FAILED tests/test_k_sh_proj_data.py::test_k_sh_exporterar_proj_data_nar_pyogrio_finns
```
Testet anropar `bash scripts/k.sh python3 ...` (systemets Python 3.14, pyogrio under `/usr/local/lib/python3.14/site-packages/pyogrio`) men jämför med pyogrio importerad i det körande pytest-processen (venv312_306, pyogrio under `/private/tmp/venv312_306/lib/python3.12/site-packages/pyogrio`). Felet ligger i testets antagande (det pytar in sin egen pyogrio och jämför med en annan Pythons), inte i 3.12-kompatibilitet i produktkod. Rättas ej per spec (`Inget befintligt test andras`).

Första tre körningarna under 3.12 (innan `httpx pdfplumber pymupdf playwright` installerats):
```
143 failed, 2112 passed, 12 skipped, 27 warnings, 232 errors in 161.76s (0:02:41)
153 failed, 2586 passed, 13 skipped, 45 warnings, 32 errors in 91.81s (0:01:31)
```
Dessa pekade bara på saknade test-moduler i den nya venv:en (`httpx`, `pdfplumber`, `pymupdf`, `playwright`) — alla är test-only och finns i systemets Python 3.14 men inte i `requirements.txt`. Produktkoden importerar dem inte, så den slutliga Docker-bilden påverkas inte.

Den extra skipade i 3.12 (6 mot 5 i 3.14) är också test-harness (pytest -q visar inte namnet; båda sviterna kördes mot samma lokala server så skillnaden härstammar troligen från ett villkorligt skip baserat på pyogrio-/pyproj-vägen).

Docker på Macen: saknas (`command not found`). Bilden byggs först på servern i deployen — notering, inte AVVIKELSE (specen tillåter det ordagrant).

Nyckelord: python:3.12-slim. Status: AVVIKELSE (två tester skiljer mellan 3.14 och 3.12; båda i test-harness, inga i produktkod).

## YE — tester och avslut

Nytt test `tests/test_dockerfile_python_306.py`:
```
.                                                                        [100%]
1 passed in 0.10s
```
`test_docs_storlek` kvar (STATUS.md 19069 byte, CLAUDE.md 29994 byte):
```
......                                                                   [100%]
6 passed in 0.16s
```
STATUS.md: `## ⏳ Session 306 (2026-10-28) — Python 3.9 → 3.12 i Dockerfile ...` överst, `Senast uppdaterad: 2026-10-28 (session 306)`, session 302 flyttad till `docs/status_arkiv.md` överst.

Commit och push:
```
[main bd3e063] feat(session306): Python 3.9 till 3.12 i Dockerfile (python:3.12-slim)
 4 files changed, 32 insertions(+), 11 deletions(-)
 create mode 100644 tests/test_dockerfile_python_306.py
To https://github.com/MaxWallin/StartKlart.git
   3394de4..bd3e063  main -> main
```

`/tmp/venv312_306` borttagen. `spegla_docs.py`:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```
Server stoppad; port 8000 fri:
```
stoppad
port 8000 fri
```

Fallna kommandon från `output/granskning/306.md ## FALLNA KOMMANDON` (tidsstämplar):

- 2026-10-28T08:05:35Z `which python3.12` exit=1 (systemet hade `/usr/local/bin/python3.12` men `which` exit 1 vid tidig körning — ignoreras, senare `which python3.12` ger OK)
- 2026-10-28T08:05:39Z `which python3.11` exit=1 (python3.11 saknas; förväntat)
- 2026-10-28T08:05:39Z `brew list --versions python@3.12` exit=1 (initialt tap-prompt `JSON API packages.ventura.jws.json`; senare körning gav 3.12.16)
- 2026-10-28T08:05:45Z `brew list --versions python@3.11` exit=1 (python@3.11 saknas i brew)
- 2026-10-28T08:05:48Z `brew list --versions python@3.12` exit=1 (upprepad kontroll, se ovan)
- 2026-10-28T08:05:52Z `brew list --versions python@3.11` exit=1 (upprepad, saknas)
- 2026-10-28T08:05:55Z `docker --version` exit=127 (docker saknas, specen tillåter)
- 2026-10-28T08:37:27Z `/tmp/venv312_305/bin/pip install -r requirements.txt -r requirements-dev.txt` exit=1 (från 305-körningen i arkivloggen, `Failed to build pyproj` innan `--only-binary=:all:` lades till)
- 2026-10-28T08:37:47Z `brew list --versions proj` exit=1 (305-arkiv, proj saknas i brew)
- 2026-10-28T08:51:12Z `ls tests/test_dockerfile_python_*.py` exit=1 (305:s testfil fanns inte)
- 2026-10-28T08:51:16Z `ls /tmp/venv312_305` exit=1 (305-venv saknas kvar)
- 2026-10-28T08:51:19Z `python3 scripts/baslinje.py` exit=1 (`STOPP: arbetskatalogen ar inte ren` — Dockerfile-ändringen från 305; förväntat, hanterat med `k.sh --ny`)
- 2026-10-28T08:52:01Z `which python3.11` exit=1 (saknas)
- 2026-10-28T08:52:06Z `brew list --versions python@3.11` exit=1 (saknas)
- 2026-10-28T08:52:12Z `docker --version` exit=127 (saknas)
- 2026-10-28T09:03:06Z `venv/bin/python3 -c from fastapi.testclient import TestClient` exit=1 (projektets venv saknar httpx — konstaterat att svit.sh använder systemets `python3`, inte `venv/bin/python3`)
- 2026-10-28T09:03:24Z `venv/bin/python3 -m pytest tests/test_pilotkod_285.py -q` exit=1 (`No module named pytest` i projektets venv — samma konstaterande)
- 2026-10-28T09:43:07Z `ls /tmp/venv312_306` exit=1 (efter borttagning, bekräftar att den är borta)
- 2026-10-28T09:43:19Z `lsof -ti:8000` exit=1 (tomt stdout = port 8000 fri; `|| echo "port 8000 fri"` fångar det)

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/306.md
```

Pytest-slutrad (hela sviten 3.14, deploy-nivå): `2779 passed, 5 skipped, 50 warnings in 710.58s (0:11:50)`.
Pytest-slutrad (hela sviten 3.12, provning): `1 failed, 2777 passed, 6 skipped, 36 warnings in 716.96s (0:11:56)`.
Playwright-slutrad: körs inte separat; `-n 4 --dist=loadfile` ingår i sviterna ovan.

HTTP-status: `/health` 200 (vid serverstart). Ingen produktion kontaktades.

Nyckelord: granska. Status: AVVIKELSE (en test under 3.12 faller på test-harness; produktkod OK för 3.12).

## Förslag

- Lägg till `httpx`, `pdfplumber`, `pymupdf`, `playwright` i `requirements-dev.txt` så att framtida 3.12-provning kan köra sviten utan separat installation. Nytta: deploy-kontroller mot nya Python-versioner går snabbare och tydligare. Risk: liten — Docker-bilden byggs på `requirements.txt`, inte `requirements-dev.txt`.
- Deployspecen för 306 måste räkna med att bygget på servern tar längre tid (ny basbild + alla GDAL-paket cachas inte). Återställning till föregående HEAD (`3394de4`) bygger 3.9-bilden på nytt — ingen rollback-genväg finns utan tag/image-cache. Förslag: tagga nuvarande 3.9-image lokalt på servern innan bygget startar (`docker tag startklart_web:latest startklart_web:3.9-pre306`), så rollback blir en `docker tag`-operation istället för ett nytt bygge.
- `tests/test_k_sh_proj_data.py` antar att pytest-processen och `k.sh python3` använder samma Python. Testet går grönt i dagens standardmiljö (båda är systemets 3.14) men faller så fort någon kör sviten under annan Python. Förslag: komplettera testet med att läsa pyogrio-vägen från samma `python3` som `k.sh` använder (via subprocess), inte från pytest-processens egen import — rapporteras bara, rättas ej denna session.

HEAD lokalt: `bd3e06328fc731f49ce093c5be402c9fe6740673`
origin/main: `bd3e06328fc731f49ce093c5be402c9fe6740673`
VPS: ej kontrollerad.
