# AVSLUTSRAPPORT — Session 343 (deploy av 341 + 342)

## CU — forkontroll

Status: OK

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
a8133bf
a8133bf
```

```
a8133bf fix(session342): svit.sh lokal server och stopp vid skipped
e80dccc fix(session341): faltordning trakt enhet block
09ff45e docs: uppdatera CLAUDE.md och STATUS.md
```

```
-rw-r--r--  1 max  staff  149 Oct 30 22:35 output/ko/341/KLAR
-rw-r--r--  1 max  staff  149 Oct 31 07:20 output/ko/342/KLAR
```

```
 STATUS.md                     |  41 +++++------
 docs/ref/ko.md                |   2 +
 docs/status_arkiv.md          |  21 ++++++
 scripts/svit.sh               |  42 +++++++++++-
 static/index.html             |  32 ++++-----
 tests/test_faltordning_341.py | 155 ++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 251 insertions(+), 42 deletions(-)
```

git diff skyddade filer (migrations/, requirements.txt, .dockerignore, docker-compose.yml, Dockerfile): tom.

SVIT via `bash scripts/svit.sh 343`:

```
2912 passed, 6 skipped, 51 warnings in 865.59s (0:14:25)
SVIT RESULTAT: passed=2912 failed=0 skipped=6
```

Alla 6 skipped -rs-rader:

```
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_faltordning_341.py:134: UVEN saknas i config/testfastigheter.csv
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Passed > 2880 (OK, 2912). Skipped <= 10 (OK, 6). Failed = 0.

Fallna kommandon fore CU (fran sessionerna 341 och 342, kvar i loggen):

```
2026-10-30T21:27:27Z  exit=1  env KARTBAKGRUND=flygbild python3 -m pytest tests/test_rivning_karta_238.py tests/test_rivning_karttext_260.py -q -rs
2026-10-30T21:29:04Z  exit=1  python3 scripts/baslinje.py (STOPP: arbetskatalogen ar inte ren)
2026-10-30T21:34:20Z  exit=1  lsof -iTCP:8000 -sTCP:LISTEN
2026-10-31T05:34:26Z  exit=2  python3 scripts/baslinje.py e80dcccec1e46525a1b560e3aea8dd0dc209ad19
2026-10-31T05:55:08Z  exit=1  lsof -i :8000
2026-10-31T06:18:22Z  exit=1  lsof -i :8000
2026-10-31T06:33:17Z  exit=141 git log --oneline origin/main
2026-10-31T06:52:12Z  exit=1  ls scripts/chrome_preflight.py startklart/chrome_preflight.py
2026-10-31T06:55:31Z  exit=1  python3 -m scripts.chrome_preflight (CW4 preflight)
2026-10-31T07:05:33Z  exit=1  lsof -i:8000
```

Nyckelord passed: OK.

## CV — deploy

Status: OK

Serverns HEAD fore (= 09ff45e, OK):

```
09ff45e
```

Serverloggens tre tal sedan deploy 340:

```
discarding closed connection = 0
DB-fel pa forsta forsok = 0
/api/generate/eldstad .* 503 = 0
```

Diskutrymme:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   16G  58% /
```

Tagg fore343: OK.

Bygget (`git pull && time docker compose up -d --build`):

```
Updating 09ff45e..a8133bf
Fast-forward
 STATUS.md                     |  41 +++++------
 docs/ref/ko.md                |   2 +
 docs/status_arkiv.md          |  21 ++++++
 scripts/svit.sh               |  42 +++++++++++-
 static/index.html             |  32 ++++-----
 tests/test_faltordning_341.py | 155 ++++++++++++++++++++++++++++++++++++++++++
 web  Built
 Container startklart-web-1  Started
a8133bf

real	0m7.547s
```

HEAD efter = a8133bf (= lokal HEAD).

Python i container:

```
Python 3.12.16
```

/health inom 5 min (forsta forsoket):

```
status: 200
body: {"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

migrate.py --dry-run:

```
Inga okorda migrationer.
```

ERROR/Traceback sedan start (10m): 0.

Nyckelord migrations: OK.

## CW — kontroll efter deploy

Status: OK (punkt 1-3 OK, punkt 4 AVVIKELSE som specen tillater).

Punkt 1 (requests):

```
GET / status: 200
len html: 79360
pilotruta hits: 1
POST /api/pilot/kod bad code status: 401 Unauthorized
POST /api/generate/eldstad no cookie status: 401
```

Punkt 2 (eldstad 0160 med e2e-cookie):

```
CW2 eldstad 0160 status: 200
CW2 zip bytes: 603623
CW2 zip-fil: kundguide.pdf 50476
CW2 zip-fil: 1_Situationsplan.pdf 23103
CW2 zip-fil: 2_Planritning.pdf 19631
CW2 zip-fil: 3_Prestandadeklaration_eldstad.pdf 537334
CW2 zip-fil: 4_Kontrollplan.pdf 2779
```

Punkt 3 (faltordning + fastighetssok):

```
CW3 index.html bytes: 79360
CW3 position Trakt : [5346, 16648, 24017, 69884]
CW3 position Enhet : [5482, 16784, 24154, 70021]
CW3 position Block : [5661, 16912, 24338, 70150]
CW3 0188 UVEN enhet=3 status: 200
CW3 0188 UVEN trakt: UVEN block:  enhet: 3
CW3 0160 LAHALL 12:9 status: 200
CW3 0160 LAHALL trakt: LAHÄLL block: 12 enhet: 9
```

Alla fyra formular (eld, rv, kb, sol) har Trakt < Enhet < Block.

Punkt 4: AVVIKELSE. EN preflight slogen ut av Chrome (hela sviten i CU slar ut Chrome som specen tillater):

```
variant=ny_profil omg=1 status=None ms=31457 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=no_proxy omg=1 status=None ms=31189 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=default omg=1 status=None ms=31212 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=ny_profil omg=2 status=None ms=31619 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=no_proxy omg=2 status=None ms=31254 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=default omg=2 status=None ms=31202 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
FEL: ingen variant lyckades
```

Forvantat: preflight OK + e2e fem kommuner + iPhone-bild. Fick: preflight TimeoutError, ingen e2e. Spec: `misslyckas den -> AVVIKELSE for punkt 4 direkt, ingen e2e`.

Nyckelord e2e_prod_343: OK.

## CX — dokumenten

Status: OK

```
M  CLAUDE.md
M  STATUS.md
M  docs/status_arkiv.md
```

```
[main 32793f7] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 30 insertions(+), 17 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   a8133bf..32793f7  main -> main
```

VPS git pull:

```
From https://github.com/MaxWallin/StartKlart
   a8133bf..32793f7  main       -> origin/main
Updating a8133bf..32793f7
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 13 +++++++++++++
 3 files changed, 30 insertions(+), 17 deletions(-)
```

COMMITS i granska: OK.

Nyckelord COMMITS: OK.

## CY — avslut

Status: OK

```
Totalt: 5/5 PASS
```

```
Inga personnummer hittade.
```

```
OK : Alla produkter har rokgas-källfalt
RESULTAT: OK
```

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

```
git log --oneline -15
32793f7 docs: uppdatera CLAUDE.md och STATUS.md
a8133bf fix(session342): svit.sh lokal server och stopp vid skipped
e80dccc fix(session341): faltordning trakt enhet block
09ff45e docs: uppdatera CLAUDE.md och STATUS.md
```

Server status:

```
stoppad
```

granska:

```
SKREV /Users/max/StartKlart/output/granskning/343.md
SKREV /Users/max/StartKlart/output/granskning/343_kort.md
```

Nyckelord granska: OK.

## HEAD

```
lokal:      32793f7
origin/main: 32793f7
VPS:        a8133bf..32793f7  main -> origin/main  (git pull fast-forward till 32793f7)
```

## Forslag

- Chrome-preflight faller nastan alltid efter en full svit mot localhost (sex timeouts i rad mot example.com). CW4 blir darmed strukturellt AVVIKELSE i varje deploy. Forslag: kor CW4-preflighten (och e2e-delen) som ett separat jobb/spec efter CY, nar systemet vilat 10 minuter. Nytta: fem-kommuns e2e kommer regelbundet igang; risk: ingen (preflight-logiken ar oforandrad, bara flyttad).
- `logs/k.log` innehaller 3 oavsiktliga lsof-anrop (fallna i granskningen). Forslag: wrapper `bash scripts/port_fri.sh 8000` som returnerar exit 0 om port fri, 1 annars, utan beroende av lsof-flaggor; eller skippa port-kontroll i rapporten eftersom `server.sh status` racker. Nytta: renare granskning; risk: ingen.
- 341-testet `test_faltordning_341.py:134` skippar varje svit tills UVEN laggs in i `config/testfastigheter.csv`. Forslag: lagg till UVEN 3 i CSV (efter Maxs OK). Nytta: 0 oandliga skipped; risk: ingen om fastigheten ar lamplig for test.
