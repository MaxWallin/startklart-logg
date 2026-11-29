# AVSLUTSRAPPORT — Session 328

Spec: `output/spec/328_deploy_319_327.md` (5330 B).
Rapportrad: BB, BC, BD, BE, BF.

## BB — förkontroll

Status: OK.

Baslinje OK; HEAD = origin/main = `a285c83`. git log innehåller session319/320/322/324/327; `output/ko/327/KLAR` finns. Diff mot `migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile` tom. Hela sviten via `bash scripts/svit.sh 328`.

```
BASLINJE anvander HEAD a285c83e3f830299794a3d2f59478c28965dbc7a
BASLINJE OK
```

```
a285c83 fix(session327): bokstavliga fd.append for vaggfalten
75f1efa fix(session324): gamla vaggrutan dold i kundflodet
096f3ca docs: ihopslagning natt/2026-10-29 (session 323)
d21df4d fix(session322): stavning innervagg/yttervagg/vagg i planritningens avstandsrad
604b8e9 feat(session321): e2e_prod klick till inre polygon + Contura KAND
0d08dc6 fix(session320): unicode minus i PNG + DOM-overlay for A/B/C och eldstad
dabeb62 feat(session319): dra eldstaden, Vrid 90, A/B/C-zoner, serverklamp
9d77f18 docs: STOPP session 318 (punkt 5 kraver andrade testforvantningar)
```

```
 STATUS.md                                    |  45 +--
 docs/status_arkiv.md                         |  94 +++++
 scripts/e2e_319.py                           | 156 +++++++++
 scripts/e2e_320.py                           |  37 ++
 scripts/e2e_prod.py                          |  46 ++-
 scripts/kontrollera_integritet.py            |  11 +-
 startklart/generators/planritning_inomhus.py | 225 +++++++++---
 startklart/routes/eldstad.py                 |  40 ++-
 startklart/rules/placering_zoner.py          | 130 +++++++
 static/css/main.css                          |  17 +-
 static/index.html                            |   8 +
 static/js/eldstad.js                         | 496 ++++++++++++++++++++++++---
 tests/test_dolj_vaggruta_324.py              | 102 ++++++
 tests/test_integritet_kand_321.py            |  68 ++++
 tests/test_placering_zoner_319.py            | 134 ++++++++
 tests/test_placering_zoner_ui_319.py         | 268 +++++++++++++++
 tests/test_planritning_rum_ui_316.py         |   7 +-
 tests/test_rattning_320.py                   | 156 +++++++++
 tests/test_stavning_322.py                   |  80 +++++
 tests/test_steg3_nara_yttervagg.py           |   8 +-
 20 files changed, 1979 insertions(+), 149 deletions(-)
```

```
2849 passed, 5 skipped, 51 warnings in 756.58s (0:12:36)
```

## BC — deploy

Status: OK.

Serverns HEAD före = `ba5abfd`. Serverloggens tre tal sedan deploy 317: 0 / 0 / 0. Disk 16 G ledigt. Tag `startklart-web:fore328` satt. Bygget tog `real 0m8.365s` (CACHED layers). Container startat. Serverns HEAD efter = `a285c83`. `/health` 200 med `migrations: ok` på första pollen. Python 3.12.16. `migrate.py --dry-run` tomt. 0 ERROR/Traceback sedan start.

```
ba5abfd
```

```
0
0
0
```

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   16G  57% /
```

```
From https://github.com/MaxWallin/StartKlart
   ba5abfd..a285c83  main            -> origin/main
Updating ba5abfd..a285c83
Fast-forward
...
 Container startklart-web-1  Started

real	0m8.365s
user	0m0.371s
sys	0m0.146s
a285c83
```

```
poll=0 status=200 elapsed=0.6s
{
  "status": "ok",
  "auth": "ok",
  "migrations": "ok",
  "storage": "r2"
}
MIGRATIONS OK
```

```
Python 3.12.16
Inga okorda migrationer.
0
```

## BD — kontroll efter deploy (inget mejl)

Status: AVVIKELSE (punkt 4). Punkt 1-3 OK, punkt 4 (preflight + e2e) AVVIKELSE pga chrome_preflight-fel i 40 min (känt efter hela sviten).

Punkt 1 (requests, utan cookie):
```
GET / 200 79212 bytes
has pilotruta cards: True
title: <title>StartKlart</title>
POST /api/pilot/kod status 401 {"fel":"fel kod"}
POST /api/generate/eldstad utan cookie status 401 {"pilot":"kod_kravs"}
```

Punkt 2 (0160 LAHALL 12:9 med e2e-cookie):
```
BD2 0160 status 200
BD2 run_id eldstad_taby_lahall_12_9_f18b0563
BD2 zip bytes 603789
BD2 zip-fil kundguide.pdf 50476
BD2 zip-fil 1_Situationsplan.pdf 23103
BD2 zip-fil 2_Planritning.pdf 20495
BD2 zip-fil 3_Prestandadeklaration_eldstad.pdf 537334
BD2 zip-fil 4_Kontrollplan.pdf 2779
```

Punkt 3 (0117 MARGRETELUND 13:4 med antal_vaningar=2, rum_namn='Vardagsrum', rum_overvaning='Sovrum', vagg_bak_finns=ja, vagg_bak_cm=30, vagg_bak_brannbar=ja — fältnamn enligt eldstad.py `vagg_bak_finns/cm/brannbar`, `vagg_vanster_*`, `vagg_hoger_*`, `antal_vaningar`, `eldstad_vaning`, `rum_namn`, `rum_overvaning`, `placement_x`, `placement_y`):

```
BD3 placement lokalt (8.49, 8.04) bounds (0.0, 0.0, 16.982649636804126, 16.079080796800554)
BD3 0117 status 200
BD3 run_id eldstad_osteraker_margretelund_13_4_0cc22d58
BD3 zip bytes 606572
BD3 zip-fil kundguide.pdf 51329
BD3 zip-fil 1_Planritning.pdf 23541
BD3 zip-fil 2_Prestandadeklaration_eldstad.pdf 537334
BD3 zip-fil 3_Situationsplan.pdf 22768
BD3 zip-fil 4_Kontrollplan.pdf 2793
BD3 PDF text (klipp):
meter (skala 1:100)
meter (skala 1:100)
Planritning – Eldstad – Bottenvåning (skala 1:100)
Österåker Margretelund 13:4
E
VARDAGSRUM
30 cm (uppgift från kund)
Skorstenen passerar övervåningen i: Sovrum
Avstånd till vägg: bakom innervägg ca 30 cm (brännbar, uppgift från kund); vänster ingen info; höger ingen info
Ytterväggens insida
Brandavstånd 500 mm
Skala 1:100 (A4)

BD3 CHECK VARDAGSRUM: OK
BD3 CHECK Avstånd till vägg: OK
BD3 CHECK innervägg: OK
BD3 CHECK EJ innervagg: OK
```

Klampningstest (placering 0,1 m från yttervägg -> inom byggnad men utanför inre polygon):
```
klampplacering status 200
run_id eldstad_osteraker_margretelund_13_4_d416b16b
```
Klampningstest (placering 2 m utanför byggnadsbounds -> validation guard):
```
BD3 klamptest utanfor placement=(18.98, 8.04) status 400
BD3 klamp body: {"detail":"Placeringen ligger utanför byggnaden"}
```

Planritning renderad till `output/e2e_prod_328/0117_planritning.png` (2339 x 1654 px via pymupdf dpi=200) och öppnad med Read. Jag ser: inre linje (streckad svart) parallell med yttre svart linje (yttervägg); rumsnamnet `VARDAGSRUM` ovanför eldstaden; eldstadens riktning (orange rektangel pekande mot bakre vägg); röd måttlinje från eldstaden till ytterväggens insida (`Brandavstånd 500 mm` i legend); kort innerväggssegment markerat med texten `vägg (uppgift från kund)` nära eldstaden; textraden `Avstånd till vägg: bakom innervägg ca 30 cm (brännbar, uppgift från kund); vänster ingen info; höger ingen info` längst ner. Raden `Skorstenen passerar övervåningen i: Sovrum` syns också.

Punkt 4 (preflight + e2e): chrome_preflight kördes 8 gånger med 5 min emellan (totalt 40 min). Alla kör gav `TimeoutError Page.goto example.com (30 s)` i båda omgångar per variant (ny_profil / no_proxy / default). AVVIKELSE: ingen e2e på fem kommuner.

```
  variant=no_proxy omg=2 status=None ms=31231 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
  variant=default omg=2 status=None ms=31233 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
```

## BE — dokumenten

Status: OK.

STATUS.md 328 överst (15 986 B < 20 000); session 323 flyttad överst i `docs/status_arkiv.md`. 319/320/322/324/327 markerade `(**deployad** session 328)`. CLAUDE.md: hashen på `Produktion kör commit ...` bytt till `a285c83`, sedan 2026-10-30 (session 328). Commit `docs: uppdatera CLAUDE.md och STATUS.md` + push. Servern uppdaterad via `git pull`.

```
[main 0dfd837] docs: uppdatera CLAUDE.md och STATUS.md
```

```
To https://github.com/MaxWallin/StartKlart.git
   a285c83..0dfd837  main -> main
```

```
From https://github.com/MaxWallin/StartKlart
   a285c83..0dfd837  main       -> origin/main
Updating a285c83..0dfd837
Fast-forward
 CLAUDE.md                  |   2 +-
 STATUS.md                  |  30 +++---
 docs/status_arkiv.md       |  17 +++-
 scripts/bd_requests_328.py | 221 +++++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 252 insertions(+), 18 deletions(-)
 create mode 100644 scripts/bd_requests_328.py
```

## BF — avslut

Status: OK.

`pilotklart.py` -> `5/5 PASS`. `sok_personnummer.py` -> inga träffar. `kontrollera_integritet.py` -> `RESULTAT: OK`. `spegla_docs.py` -> 36 filer. `git_log.txt` har docs-committen överst. Server stoppad (port 8000 fri). `granska.py --session 328 --bas ba5abfd` skrev `output/granskning/328.md`.

```
Totalt: 5/5 PASS
```

```
Inga personnummer hittade.
```

```
RESULTAT: OK
```

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

```
git log --oneline -15
0dfd837 docs: uppdatera CLAUDE.md och STATUS.md
a285c83 fix(session327): bokstavliga fd.append for vaggfalten
75f1efa fix(session324): gamla vaggrutan dold i kundflodet
096f3ca docs: ihopslagning natt/2026-10-29 (session 323)
```

```
stoppad
```

```
SKREV /Users/max/StartKlart/output/granskning/328.md
```

### FALLNA KOMMANDON (ur `output/granskning/328.md`)

Tidsstämplarna nedan är rått listade från granskningens avsnitt FALLNA KOMMANDON (de flesta är arkivlogg från sessionerna 319-327 och chrome_preflight-körningarna 10:04-10:59, samt två botemodell-fel i BD-skripten innan `/fastighet/search` och `/files/`-prefixet rättades):

```
2026-10-29T17:48:00Z  lsof -i:8000  (ingen server lyssnade)
2026-10-29T18:38:58Z  pytest tests/test_placering_zoner_319.py -v (1 failed)
2026-10-29T18:53:20Z  time.sleep(500) avbröts av Playwright TimeoutError
2026-10-29T18:57:48Z  time.sleep(500) avbröts av Playwright TimeoutError
2026-10-29T19:13:53Z  lsof -i:8000
2026-10-29T19:53:52Z  lsof -ti:8000
2026-10-29T20:13:27Z  ls output/e2e_321/ (mapp fanns inte än)
2026-10-29T20:13:33Z  e2e_prod.py 0115 (klick)
2026-10-29T20:15:39Z  e2e_prod.py 0117 (klick)
2026-10-29T20:22:50Z  e2e_prod.py 0162 (nav)
2026-10-29T20:23:43Z  e2e_prod.py 0162 (nav)
2026-10-29T20:28:11Z  pytest integritet 3 failed
2026-10-29T20:28:58Z  pytest integritet 1 failed
2026-10-29T20:35:22Z  lsof -i :8000
2026-10-29T21:17:54Z  lsof -i :8000
2026-10-30T05:35:08Z  baslinje.py --head med fel hash
2026-10-30T05:44:03Z  lsof -i :8000
2026-10-30T06:48:50Z  rg (saknas, bytte till grep)
2026-10-30T06:58:00Z  lsof -i :8000
2026-10-30T08:49:35Z  pytest frontend_kontrakt 1 failed (före 327-fix)
2026-10-30T08:49:55Z  lsof -iTCP:8000
2026-10-30T09:08:54Z  pytest frontend_kontrakt 1 failed
2026-10-30T09:17:22Z  lsof -i :8000
2026-10-30T09:31:48Z  TZ=... date (bash tolkade som program; bytte till bash -c)
2026-10-30T09:32:26Z  git log | head gav SIGPIPE 141
2026-10-30T09:49:32Z  grep produkter_verifierade.jsonl (fel sökväg)
2026-10-30T09:49:37Z  import startklart.produktregister (fel modulnamn, bytte till /api/produkter)
2026-10-30T09:51:25Z  grep lantmateriet/ (fel sökväg)
2026-10-30T09:51:47Z  bd_requests_328.py 405 (fel route, /api/fastighet -> /fastighet)
2026-10-30T09:52:20Z  bd_requests_328.py zip-url relativ (lade till /files/)
2026-10-30T09:55:14Z  pkill -f .playwright (inga processer)
2026-10-30T09:58:59Z  ls tasks-mappen (empty output)
2026-10-30T10:04:27Z  chrome_preflight omg 2
2026-10-30T10:13:37Z  chrome_preflight omg 3
2026-10-30T10:22:45Z  chrome_preflight omg 4
2026-10-30T10:31:57Z  chrome_preflight omg 5
2026-10-30T10:41:05Z  chrome_preflight omg 6
2026-10-30T10:50:14Z  chrome_preflight omg 7
2026-10-30T10:59:23Z  chrome_preflight omg 8
```

### HEAD lokalt / origin / VPS

```
HEAD lokalt : 0dfd837 docs: uppdatera CLAUDE.md och STATUS.md
origin/main : 0dfd837 (samma)
VPS         : 0dfd837 (ur BE:s git pull: a285c83..0dfd837 main -> origin/main; Fast-forward Updating a285c83..0dfd837)
```

### Förslag

1. **chrome_preflight behöver undersökas** — timeout mot example.com inträffar efter hela sviten även efter macstart från föregående kväll. Session 309 provade `--disable-quic`; nästa steg kan vara att skippa preflight och gå direkt på startklart.ai (fem failures i rad är billigare än 40 min preflight-väntan).
2. **BD-helper `scripts/bd_requests_328.py` kan generaliseras** till `scripts/bd_requests.py --session N --kommuner 0117,0160 --rum Vardagsrum` så framtida deploys slipper en ny fil per gång (och route `/fastighet/search` + zip-prefix `/files/` dokumenteras i hjälpen).
3. **Produktionens validation guard i `eldstad.py:820` (`buffer(0.5)`) kunde logga INFO istället för 400** när placeringen är nära men utanför byggnadsboundsen (och istället klampa) — vore mer förlåtande för kunden, men ingen akut rättning.
