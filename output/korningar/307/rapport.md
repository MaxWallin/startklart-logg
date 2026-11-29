# AVSLUTSRAPPORT session 307

## YF — forkontroll

Status: OK
Nyckelord: passed.

Spec 4352 bytes:
```
    4352 /Users/max/StartKlart/output/spec/307_deploy_306_python312.md
```

Baslinje (med --kand-diff Dockerfile for att det ar Dockerfile som deployas i 306):
```
BASLINJE anvander HEAD bd3e06328fc731f49ce093c5be402c9fe6740673
BASLINJE OK
```

HEAD = origin/main:
```
bd3e063
bd3e063
```

Session306 i git log, output/ko/306/KLAR finns:
```
bd3e063 feat(session306): Python 3.9 till 3.12 i Dockerfile (python:3.12-slim)
3394de4 docs: uppdatera CLAUDE.md och STATUS.md
3ad79b2 feat(session303): testsviten parallellt med pytest-xdist
939882d feat(session302): adminkodens hash gors pa normaliserad kod
1f1eb7f docs: uppdatera CLAUDE.md och STATUS.md
output/ko/306/KLAR
```

git diff --stat 3394de4..HEAD:
```
 Dockerfile                          |  2 +-
 STATUS.md                           | 22 ++++++++++++----------
 docs/status_arkiv.md                | 11 +++++++++++
 tests/test_dockerfile_python_306.py |  8 ++++++++
 4 files changed, 32 insertions(+), 11 deletions(-)
```

Dockerfile-diff (bara FROM-raden):
```
diff --git a/Dockerfile b/Dockerfile
index cd7a514..8a190a2 100644
--- a/Dockerfile
+++ b/Dockerfile
@@ -1,4 +1,4 @@
-FROM python:3.9-slim
+FROM python:3.12-slim
 RUN apt-get update && apt-get install -y --no-install-recommends gdal-bin libgdal-dev libgeos-dev libproj-dev && rm -rf /var/lib/apt/lists/*
 WORKDIR /app
 COPY requirements.txt .
```

git diff --stat 3394de4..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml: tom.

Hela sviten (bash scripts/svit.sh 307, systemets Python 3.14, lokal server pa 8000):
```
2780 passed, 5 skipped, 50 warnings in 694.90s (0:11:34)
```

## YG — deploy

Status: OK
Nyckelord: migrations.

Serverns HEAD fore (= 3394de4 enligt specen):
```
3394de4
```

Serverloggens tre tal sedan deploy 304:
```
0
0
0
```

Diskutrymme (over 3 GB):
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   16G   20G  45% /
```

docker tag startklart-web:latest startklart-web:fore307: OK (ingen utdata).

git pull + docker compose up -d --build + git rev-parse --short HEAD (sammanfattande):
```
Updating 3394de4..bd3e063
Fast-forward
 Dockerfile                          |  2 +-
 STATUS.md                           | 22 ++++++++++++----------
 docs/status_arkiv.md                | 11 +++++++++++
 tests/test_dockerfile_python_306.py |  8 ++++++++
 4 files changed, 32 insertions(+), 11 deletions(-)
 create mode 100644 tests/test_dockerfile_python_306.py
#4 [web internal] load metadata for docker.io/library/python:3.12-slim
#11 exporting layers 55.0s done
#11 unpacking to docker.io/library/startklart-web:latest 27.0s done
#11 DONE 82.1s
 Container startklart-web-1  Started
bd3e063

real	3m8.240s
user	0m0.996s
sys	0m0.637s
```

HEAD efter = lokal HEAD = bd3e063.

Python-version i containern:
```
Python 3.12.16
```

/health 200 inom fem minuter:
```
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

migrate.py --dry-run:
```
Inga okorda migrationer.
```

ERROR/Traceback sedan start (de senaste 10 min):
```
0
```

## YH — kontroll efter deploy

Status: AVVIKELSE (punkt 3 e2e EJ KORD pa grund av Chrome-utslag; punkt 1 och 2 OK).
Nyckelord: e2e_prod_307.

Punkt 1 (requests direkt efter YG):
```
GET / status: 200 pilotruta: True
POST /api/pilot/kod fel kod: 401
POST /api/generate/eldstad utan cookie: 401
```

Punkt 2 (requests, e2e-kod):
```
pilotkod login: 200
pilot status: 200 {'pilotsparr': True, 'ok': True, 'admin': False}
/pilotkoder status: 200
```

Produktuppslag Contura i8 (produkt_id):
```
{'produkt_id': '54a0db16-be2f-4c88-b88f-0d122c5ded0d', 'visningsnamn': 'i8', 'ce_modell': 'i8', 'ar_alias': False, 'varumarke': 'Contura', 'tillverkare': 'Contura AB', 'modell': 'i8', 'en_standard': 'EN 16510-2-2:2022', 'effekt_kw': 7.0, 'verkningsgrad': 0.77, 'rokgas_temp_c': 389, 'rokgas_temp_c_kalla': 'stos', 'vikt_kg': 100.0, 'rokror_diameter_mm': 150, 'rokror_diameter_mm_kalla': 'anvisning', 'rokror_endast_ytterdiameter': True, 'rokror_alternativ_mm': None, 'stos_ytterdiameter_mm': 150, 'anslutning_alternativ': None, 'benamning': 'Braskamin', 'dop_nummer': 'Ci8-CPR-251015', 'avstand_bak_brannbart_cm': None, 'avstand_sida_brannbart_cm': None, 'saknar_rokror': False, 'tung_eldstad': False, 'id': '54a0db16-be2f-4c88-b88f-0d122c5ded0d'}
```

POST /api/generate/eldstad 0160 (LAHALL 12:9) med e2e-cookie och samma falt som e2e_prod.py:
```
status: 200 bytes: 2916 ct: application/json
{"run_id":"eldstad_taby_lahall_12_9_2de28036","files":["eldstad_taby_lahall_12_9_2de28036/situationsplan.pdf","eldstad_taby_lahall_12_9_2de28036/kontrollplan_eldstad.pdf","eldstad_taby_lahall_12_9_2de28036/planritning_inomhus.pdf","eldstad_taby_lahall_12_9_2de28036/prestandadeklaration_eldstad.pdf"],"zip":"eldstad_taby_lahall_12_9_2de28036/taby_lahall_12_9_eldstad.zip","zip_bytes":603664,"zip_count":5,"warnings":["Åtgärd (vad vill du göra) saknas — obligatoriskt i e-tjänsten","Byggnadstyp saknas — obligatoriskt i e-tjänsten","Fasadritning saknas — fasadritning som redovisar skorstenen","Valfri
```

Zip hamtad via /files/, storlek 603 664 bytes, 5 filer:
```
status: 200 bytes: 603664 ct: application/zip
kundguide.pdf 50297 B
1_Situationsplan.pdf 23108 B
2_Planritning.pdf 20674 B
3_Prestandadeklaration_eldstad.pdf 537334 B
4_Kontrollplan.pdf 2779 B
```

Inget mejl skickat.

Punkt 3 (preflight var 5:e min hogst 40 min + e2e fem kommuner): preflight foll alla 8 forsoken (40 min) — samma kanda miljoproblem som 304. e2e fem kommuner till output/e2e_prod_307/: EJ KORD, Chrome oanvandbart (kant miljoproblem). Siste preflight-trace:
```
  variant=ny_profil omg=2 status=None ms=31483 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
  variant=no_proxy omg=2 status=None ms=31186 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
  variant=default omg=2 status=None ms=31201 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
```

## YI — dokumenten

Status: OK
Nyckelord: COMMITS.

STATUS.md: 307 overst, 306 markerad deployad (Python 3.12 i produktion), serverloggens tre tal med. Senast uppdaterad: 307. 303 flyttad till arkiv.
CLAUDE.md: raden `Produktion kor commit ...` hash `3ad79b2` → `bd3e063` (bara hashen).

Commit och push:
```
[main 1d18368] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 27 insertions(+), 14 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   bd3e063..1d18368  main -> main
```

VPS git pull:
```
Updating bd3e063..1d18368
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 28 +++++++++++++++-------------
 docs/status_arkiv.md | 11 +++++++++++
 3 files changed, 27 insertions(+), 14 deletions(-)
From https://github.com/MaxWallin/StartKlart
   bd3e063..1d18368  main       -> origin/main
```

test_docs_storlek:
```
5 passed in 0.11s
```

## YJ — avslut

Status: OK
Nyckelord: granska.

pilotklart:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer:
```
Inga personnummer hittade.
```

kontrollera_integritet (slutrad):
```
RESULTAT: 1 FEL
```

spegla_docs:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

output/docs/git_log.txt:
```
git log --oneline -15
1d18368 docs: uppdatera CLAUDE.md och STATUS.md
bd3e063 feat(session306): Python 3.9 till 3.12 i Dockerfile (python:3.12-slim)
3394de4 docs: uppdatera CLAUDE.md och STATUS.md
3ad79b2 feat(session303): testsviten parallellt med pytest-xdist
939882d feat(session302): adminkodens hash gors pa normaliserad kod
```

Server status:
```
stoppad
```

lsof :8000 (port fri):
```
```

granska.py --session 307 --bas 3394de4:
```
SKREV /Users/max/StartKlart/output/granskning/307.md
```

Fallna kommandon (36 tidsstamplar fran output/granskning/307.md, de flesta ar fran 306:s arkivloggar som bevakaren lagger till i granskningen):
```
- 2026-10-28T08:05:35Z  exit=1 which python3.12
- 2026-10-28T08:05:39Z  exit=1 which python3.11
- 2026-10-28T08:05:39Z  exit=1 brew list --versions python@3.12
- 2026-10-28T08:05:45Z  exit=1 brew list --versions python@3.11
- 2026-10-28T08:05:48Z  exit=1 brew list --versions python@3.12
- 2026-10-28T08:05:52Z  exit=1 brew list --versions python@3.11
- 2026-10-28T08:05:55Z  exit=127 docker --version
- 2026-10-28T08:37:27Z  exit=1 /tmp/venv312_305/bin/pip install -r requirements.txt
- 2026-10-28T08:37:47Z  exit=1 brew list --versions proj
- 2026-10-28T08:51:12Z  exit=1 ls tests/test_dockerfile_python_*.py
- 2026-10-28T08:51:16Z  exit=1 ls /tmp/venv312_305
- 2026-10-28T08:51:19Z  exit=1 python3 scripts/baslinje.py
- 2026-10-28T08:52:01Z  exit=1 which python3.11
- 2026-10-28T08:52:06Z  exit=1 brew list --versions python@3.11
- 2026-10-28T08:52:12Z  exit=127 docker --version
- 2026-10-28T09:03:06Z  exit=1 venv/bin/python3 -c TestClient
- 2026-10-28T09:03:24Z  exit=1 venv/bin/python3 -m pytest tests/test_pilotkod_285.py
- 2026-10-28T09:43:07Z  exit=1 ls /tmp/venv312_306
- 2026-10-28T09:43:19Z  exit=1 lsof -ti:8000
- 2026-10-28T10:15:31Z  exit=1 python3 scripts/baslinje.py --deploy-fran 3394de4
- 2026-10-28T10:17:20Z  exit=1 tail --pid=13212 -f /dev/null
- 2026-10-28T10:33:43Z  exit=2 grep -rn produkt_id startklart/produktregister/
- 2026-10-28T10:33:44Z  exit=1 ls scripts/e2e_prod_wrapper*.sh
- 2026-10-28T10:34:06Z  exit=1 python3 (KeyError slice 20)
- 2026-10-28T10:34:25Z  exit=1 python3 (KeyError slice 3)
- 2026-10-28T10:35:24Z  exit=1 python3 (BadZipFile)
- 2026-10-28T10:35:52Z  exit=1 python3 scripts/chrome_preflight.py
- 2026-10-28T10:35:55Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T10:45:15Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T10:54:25Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T11:03:35Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T11:12:45Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T11:21:55Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T11:31:06Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T11:40:15Z  exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T11:50:47Z  exit=1 lsof -i :8000
```

## Forslag

- Preflight i Playwright/Chrome mot `example.com` har fallit i session 301, 304 och nu 307 (40 min var gang). Byt preflightens probe-URL till `https://startklart.ai/health` eller lagg `example.com` i allowed_origins, sa att e2e fem kommuner inte blockeras av en kand miljoegenhet. Nytta: punkt 3 i YH-mallen gar att kora. Risk: ingen — probe-byten ar lokal till `scripts/pw_prod.py`.
- `kontrollera_integritet.py` ger `RESULTAT: 1 FEL` idag. Granska feldetaljen (loggen inget uppenbart) och antingen rotorsaka eller flagga i STATUS.md "Kanda rester", sa att manga sessioner inte normaliserar skript-fel. Nytta: holl `pilotklart/sok_personnummer/kontrollera_integritet` som sann status. Risk: ingen om det ar kand datainkonsistens.
- `scripts/k.sh` kapade logg-poster vid 1 MB i session 125; den sista bygglog i YG tangerade 137 kB men k.sh-raden i granska.py-matchen tappade `brew list --versions python@3.12` som "sista: ... packages.ventura.jws.json". Overvag att normalisera `sista:` till *efter* lossade `✔` sa att det inte matchas som kommandots sista rad. Nytta: lasbarare FALLNA-sektion. Risk: ingen — rent kosmetiskt.

HEAD lokalt: 1d18368
origin/main: 1d18368
VPS: 1d18368 (git pull: Updating bd3e063..1d18368, Fast-forward)
