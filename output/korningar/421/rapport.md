# AVSLUTSRAPPORT — Session 421

Spec: `output/spec/421_deploy_403_420.md` (7117 B). HEAD vid start = `c2ae0bb`. Deploy av 400-420 av Max godkänd 2026-11-06 ('Godkänns' 06:4x + 07:4x; 10:1x UTAN ny hel svit).

## NL — förkontroll

Status: **OK**. passed.

Baslinje: `git switch main` → `Already on 'main'`, `git pull --ff-only` → `Already up to date.`, HEAD = origin/main = `c2ae0bb9e2c4df5bc943abbecca4c8fc05014d6b`. KLAR-filer: 403, 406, 407, 408, 409, 411, 412, 413, 414, 416, 417, 418, 420 — alla finns.

```
Fri Nov  6 10:46:53 CET 2026
```

Commits mellan `0732215..HEAD` (18 st), alla tillhör sessionerna 400-420 eller `docs:`:

```
c2ae0bb 420: test_416 stabilt efter hela sviten - _oppna_till_steg4 som 414
5ad61c4 417: test_rattning_416 hermetisk - unpkg och OSM-mocklares i page.route
8f41aaf 416: rattning efter 414 - nockhojden visas med siffra i fasadsteget
6947da5 414: A-punkt- och cc-raderna i steg 4 + ritningars titelruta
d2fea6d 413: sakerhetssparr for inloggningsuppgifter + processdodande
603c2df 412: skala 1:100/1:400 i planritning_inomhus och situationsplan + fasadsteg-bild
619bba1 docs: uppdatera CLAUDE.md och STATUS.md
17013ec docs: uppdatera CLAUDE.md och STATUS.md
27ec624 docs: uppdatera CLAUDE.md och STATUS.md
7353fdf docs: uppdatera CLAUDE.md och STATUS.md
26f04e8 docs: uppdatera CLAUDE.md och STATUS.md
80c7e29 406: regelregister + kontrollplan eldstad enligt facit
c038659 docs: kartlaggning regler (session 405)
26993fd docs: uppdatera CLAUDE.md och STATUS.md
aa58f3e docs: ihopslagning natt/2026-11-04 (session 402)
acc2de6 merge: natt/2026-11-04 (session 400, svit.sh)
55c1a5d docs: kontroll av produktion (session 401)
7c9ca53 docs: uppdatera CLAUDE.md och STATUS.md
```

`git diff --stat 0732215..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile` är tom. `git diff 0732215..HEAD -- .dockerignore` tom (filen oförändrad).

SVIT RESULTAT från 418 (3350 passed, 2 failed, 9 skipped, 0 errors):

```
## NA — forkontroll: STOPP (2 Chrome-tester fallit i sviten och vid omkorning; passed=3350, skipped=9, errors=0)
2 failed, 3350 passed, 9 skipped, 51 warnings in 1250.83s (0:20:50)
SVIT RESULTAT: passed=3350 failed=2 errors=0 skipped=9
```

`git diff --stat 5ad61c4..HEAD` berör bara tillåtna filer (test_rattning_416.py, STATUS.md, docs/status_arkiv.md):

```
 STATUS.md                  |  19 +++--
 docs/status_arkiv.md       |   9 +++
 tests/test_rattning_416.py | 168 +++++++++++++--------------------------------
 3 files changed, 65 insertions(+), 131 deletions(-)
```

NL-tester med lokal server + `KUNDFLODE=1`:

```
tests/test_rattning_416.py ....                                          [ 18%]
tests/test_steg4_rader_414.py .............                              [ 77%]
tests/test_docs_storlek.py .....                                         [100%]
================== 22 passed, 6 warnings in 106.43s (0:01:46) ==================
```

Förväntat: 0 failed, 0 skipped. Fick: 22 passed, 0 failed, 0 skipped. Server stoppad före NM.

## NM — deploy

Status: **STOPP** (`data/regler` saknas i containern — `.dockerignore` utesluter `data/`; återställning utförd). migrations.

Tid: 10:46 CET, inom 07:00-22:30. Serverns HEAD matchar förväntat `0732215`:

```
0732215
```

Serverloggens tre tal (sedan deploy 399):

```
discarding closed connection: 0
DB-fel pa forsta forsok: 0
/api/generate/eldstad.* 503: 0
```

Disk: 15 GB fritt (60 % används):

```
/dev/sda1        38G   22G   15G  60% /
```

Taggning av image före bygget: `docker tag startklart-web:latest startklart-web:fore421` OK.

`git pull && time docker compose up -d --build && git rev-parse --short HEAD` — bygget tog 3m45s, HEAD = `c2ae0bb`:

```
#10 [web 6/6] COPY . .
#10 DONE 0.4s
#11 [web] exporting to image
#11 DONE 105.9s
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
 Container startklart-web-1  Started
real	3m45.393s
c2ae0bb
```

Python i containern:

```
Python 3.12.16
```

`docker compose exec -T web ls data/regler docs/regler`:

```
docs/regler:
kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorsten_genomforing.md
skorstenshojd_nvi3000.md
ls: cannot access 'data/regler': No such file or directory
```

Orsak: `.dockerignore` innehåller `data/` (oförändrad sedan `0732215` → NL:s diff tom); utesluter alla filer i `data/regler/` (skapade session 406) från Docker-image. Spec: `Fel: redovisa, ratta inte` + `Strular nagot i NM: kor aterstallningen direkt`.

`/health` 200 inom 5 minuter:

```
HTTP 200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

`migrate.py --dry-run`:

```
Inga okorda migrationer.
```

ERROR/Traceback sedan start: `0`.

Återställning körd: `ssh root@89.167.47.25 'cd /opt/startklart && git checkout 0732215 && docker compose up -d --build'`:

```
HEAD is now at 0732215 docs: uppdatera CLAUDE.md och STATUS.md
#10 [web 6/6] COPY . .
#10 DONE 0.4s
#11 [web] exporting to image
#11 DONE 3.4s
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
 Container startklart-web-1  Started
```

`/health` efter återställning:

```
HTTP 200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

Produktion kör nu image byggd från `0732215` (inte image byggd från `65d0133` som före NM). `startklart-web:fore421`-taggen pekar på image byggd från `65d0133`.

## NN — kontroll efter deploy

Status: **EJ KÖRD** (NM STOPP, återställning utförd — inga kontroller mot ett ej deployat 400-420). e2e_prod_421.

## NO — dokumenten

Status: **AVVIKELSE** (deploy rolled back, docs uppdaterade med rollback-information). COMMITS.

STATUS.md: session 421 överst med rollback-dokumentation, session 416 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad` ändrad till session 421.

CLAUDE.md: `Produktion kor commit`-rad **oförändrad** (`65d0133`) — spec kräver uppdatering vid lyckad deploy; här skedde rollback.

Lokal commit + push:

```
[main 8e572cf] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 19 insertions(+), 8 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   c2ae0bb..8e572cf  main -> main
```

`ssh ... git pull` på servern: **EJ KÖRD** — skulle advancera server-git till `8e572cf` medan container kör från `0732215` (desynkronisering).

Förväntat: 400-420 markeras deployade; VPS HEAD = lokal HEAD. Fick: rollback, docs reflekterar det.

## NP — avslut

Status: **OK**. granska.

`python3 scripts/pilotklart.py`:

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
```

`python3 scripts/sok_personnummer.py`:

```
Inga personnummer hittade.
```

`python3 scripts/kontrollera_integritet.py`:

```
RESULTAT: OK
```

`python3 scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Server status:

```
stoppad
```

`python3 scripts/granska.py --session 421 --bas 0732215`:

```
SKREV /Users/max/StartKlart/output/granskning/421.md
```

Port 8000 fri (server.sh status = stoppad).

## FALLNA KOMMANDON (från granskning 421)

Tidsstämplar i `output/granskning/421.md ## FALLNA KOMMANDON`:

```
2026-11-05T15:24:23Z
2026-11-05T15:24:56Z
2026-11-05T15:25:46Z
2026-11-05T15:26:51Z
2026-11-05T15:27:03Z
2026-11-05T15:27:18Z
2026-11-05T15:30:21Z
2026-11-05T15:31:09Z
2026-11-05T15:31:36Z
2026-11-05T15:32:57Z
2026-11-05T15:33:29Z
2026-11-05T17:01:16Z
2026-11-05T17:01:55Z
2026-11-05T17:03:33Z
2026-11-05T17:09:45Z
2026-11-05T17:11:12Z
2026-11-05T17:17:37Z
2026-11-05T17:56:37Z
2026-11-05T18:13:39Z
2026-11-05T18:14:04Z
2026-11-05T18:27:24Z
2026-11-05T18:28:18Z
2026-11-05T18:30:53Z
2026-11-05T19:08:25Z
2026-11-05T19:08:58Z
2026-11-05T20:04:48Z
2026-11-05T21:14:13Z
2026-11-05T21:15:11Z
2026-11-05T21:15:37Z
2026-11-05T21:24:37Z
2026-11-05T21:31:07Z
2026-11-05T21:33:20Z
2026-11-05T21:36:50Z
2026-11-05T21:38:39Z
2026-11-05T22:13:09Z
2026-11-05T22:21:02Z
2026-11-05T22:41:36Z
2026-11-05T22:42:25Z
2026-11-05T22:43:28Z
2026-11-05T22:45:38Z
2026-11-05T22:47:00Z
2026-11-05T22:48:20Z
2026-11-05T22:50:06Z
2026-11-05T22:51:27Z
2026-11-05T22:52:58Z
2026-11-05T22:54:36Z
2026-11-05T22:56:06Z
2026-11-05T22:57:39Z
2026-11-05T22:59:06Z
2026-11-05T23:00:52Z
2026-11-05T23:02:20Z
2026-11-05T23:11:15Z
2026-11-06T05:44:40Z
2026-11-06T05:46:10Z
2026-11-06T05:47:23Z
2026-11-06T06:00:16Z
2026-11-06T06:00:51Z
2026-11-06T06:04:34Z
2026-11-06T06:05:51Z
2026-11-06T06:07:11Z
2026-11-06T06:08:44Z
2026-11-06T06:10:26Z
2026-11-06T06:12:04Z
2026-11-06T06:17:22Z
2026-11-06T06:20:12Z
2026-11-06T06:20:52Z
2026-11-06T06:22:20Z
2026-11-06T06:29:02Z
2026-11-06T06:39:00Z
2026-11-06T06:43:17Z
2026-11-06T06:51:22Z
2026-11-06T06:52:37Z
2026-11-06T06:54:09Z
2026-11-06T06:55:08Z
2026-11-06T06:55:59Z
2026-11-06T06:58:17Z
2026-11-06T06:59:09Z
2026-11-06T07:01:01Z
2026-11-06T07:03:10Z
2026-11-06T07:03:31Z
2026-11-06T07:03:58Z
2026-11-06T07:04:22Z
2026-11-06T07:10:43Z
2026-11-06T07:11:33Z
2026-11-06T07:19:51Z
2026-11-06T07:58:32Z
2026-11-06T08:17:23Z
2026-11-06T08:18:51Z
2026-11-06T08:31:25Z
2026-11-06T09:01:47Z
2026-11-06T09:15:10Z
2026-11-06T09:18:20Z
2026-11-06T09:20:10Z
2026-11-06T09:21:08Z
2026-11-06T09:25:05Z
2026-11-06T09:26:55Z
2026-11-06T09:27:58Z
2026-11-06T09:31:57Z
2026-11-06T09:55:52Z
```

Enda tidsstämpel från session 421 körningar: `2026-11-06T09:55:52Z` (`ls data/regler docs/regler` i containern — orsaken till STOPP). Övriga är från sessionerna 404-420 före session 421:s start (NL började 09:46Z).

## HEAD-stämplar

- HEAD lokalt: `8e572cf7827480383f7e42cf1f5d73a97031be41`
- origin/main: `8e572cf7827480383f7e42cf1f5d73a97031be41`
- VPS: `0732215` (server-git efter rollback; NO:s `git pull` EJ KÖRD, container kör image byggd från `0732215`)

## Förslag

1. Lägg `!data/regler/` i `.dockerignore` (följer samma mönster som `.gitignore` efter 406). Utan det följer `data/regler/*.json` aldrig med in i Docker-image, och 406-regelregistret kan inte laddas i produktion.
2. Lägg till NL-regel som läser själva `.dockerignore`-filen (inte bara diffen) och kontrollerar att varken `docs/` eller `data/` utesluts. Nuvarande regel om "diff tom" missade att pre-existerande rad `data/` redan uteslöt det nya `data/regler/`.
3. Lägg till sanity-check på serverside efter bygge: `docker compose exec -T web ls data/regler` innan `/health`-kontroll, så att tomma regelkatalogen upptäcks tidigt istället för först under e2e.
