# AVSLUTSRAPPORT session 359 — Deploy av 353-356 och 358

Rapportrad: EX, EY, EZ, FA, FB.

## EX — forkontroll (passed)

Baslinje, HEAD = origin/main = 31a1a7b. Session 353-356 och 358 finns i git log; alla fem KLAR-filer finns. Diff mot dc9f2fe berör 32 filer; infrastruktur-filterad diff tom.

```
git status: nothing to commit, working tree clean
git switch main: Already on 'main'
git pull --ff-only: Already up to date.
HEAD = 31a1a7b
origin/main = 31a1a7b
```

```
31a1a7b test(session358): fyra tester foljer nya steg 1
b408af2 feat(session356): ett omrade och en innervaggsfraga
cfe4e1d feat(session355): steg 3 innerlinje pilar klickzoom
69833c5 feat(session354): byggnadsval med karta i steg 1
a7e6577 feat(session353): justeringar del A
output/ko/353/KLAR
output/ko/354/KLAR
output/ko/355/KLAR
output/ko/356/KLAR
output/ko/358/KLAR
```

Infrastrukturdiff mot dc9f2fe (migrations/, requirements.txt, .dockerignore, docker-compose.yml, Dockerfile):

```
(tom — inga träffar)
```

Sviten `bash scripts/svit.sh 359` (nohup+disown, sleep tills 'SVIT RESULTAT'):

```
2979 passed, 5 skipped, 51 warnings in 1017.67s (0:16:57)
SVIT RESULTAT: passed=2979 failed=0 skipped=5
```

De fem skipped (-rs):

```
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

Status: OK.

## EY — deploy (migrations)

Serverns HEAD före = dc9f2fe (matchar baslinjen). Serverloggens tre tal före deploy: discarding closed connection = 0, DB-fel pa forsta forsok = 0, /api/generate/eldstad 503 = 0. df -h / = 21G använt / 16G ledigt (> 3 GB). docker tag startklart-web:latest startklart-web:fore359 OK. git pull + docker compose up -d --build klart på 0m7.695s. HEAD efter = 31a1a7b. Python 3.12.16 i containern. migrate.py --dry-run → `Inga okorda migrationer.`. /health 200 första försöket (<10 s), `migrations:ok`. ERROR/Traceback senaste 10 min = 0.

```
dc9f2fe   (serverns HEAD före, matchar)
discarding closed connection = 0
DB-fel pa forsta forsok = 0
/api/generate/eldstad 503 = 0
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   16G  58% /
```

Bygget (git pull → docker compose up -d --build):

```
Updating dc9f2fe..31a1a7b
Fast-forward
 ... (32 filer, 2976 insertions, 798 deletions)
 Container startklart-web-1  Recreate
 Container startklart-web-1  Started
31a1a7b
real    0m7.695s
user    0m0.356s
sys     0m0.202s
```

```
Python 3.12.16
Inga okorda migrationer.
```

```
/health inom försök 1: {"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
docker compose logs --since 10m web | grep -c -E "ERROR|Traceback" = 0
```

Status: OK.

## EZ — kontroll efter deploy (e2e_prod_359)

Punkt 1 (requests mot https://startklart.ai):

```
P1_GET_ROOT: 200 len=81648 pilot=True
P1_FEL_KOD: 401 {"fel":"fel kod"}
P1_INGEN_COOKIE: 401 {"pilot":"kod_kravs"}
```

Punkt 2 (med e2e-cookie, Contura i8 produkt_id, placement 2.0/2.0, montor_firma):

(a) 0160 LAHÄLL 12:9 med innervagg_finns=ja, sidor=framfor,vanster, brannbar=ja; zip innehåller planritning med rätt rad och två avståndspilar men ingen Avstånd-till-vägg-rubrik:

```
P2A_BYGG_CENTER: 59.42354257752156 18.070780514752986
P2A_STATUS: 200
P2A_ZIP_PATH: eldstad_taby_lahall_12_9_91e22dd6/taby_lahall_12_9_eldstad.zip
P2A_ZIP_BYTES: 604513
P2A_ZIP_COUNT: 5
P2A_ZIP_FILER: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
P2A_HAR_INNERV_RAD: True
P2A_METER_ETIKETTER: 2 st: ['0,3 m', '0,4 m']
P2A_HAR_AVSTAND_RUBRIK: False
```

(b) 0188 MARUM 8:32 utan rokror_diameter_mm, innervagg_finns=nej, 'Ingen innervägg inom 1 m' finns i planritningen:

```
P2B_BYGG_CENTER: 59.83717775376585 19.015861488377258
P2B_STATUS: 200
P2B_ZIP_PATH: eldstad_norrtalje_marum_8_32_95c2af08/norrtalje_marum_8_32_eldstad.zip
P2B_ZIP_BYTES: 602614
P2B_ZIP_COUNT: 5
P2B_ZIP_FILER: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
P2B_HAR_INGEN_INNERV: True
```

(c) 0160 utan rokror_diameter_mm → 200 (**AVVIKELSE: Förväntat 400, fick 200**). Orsak: valj_basta_dop ersätter Contura i8 (EN 16510, utan rokror_diameter_mm i specs) med en EN 13229-variant som har rokror_diameter_mm i registret, så 400-checken i startklart/routes/eldstad.py:584 utlöses inte.

```
P2C_STATUS: 200
P2C_BODY: {"run_id":"eldstad_taby_lahall_12_9_e77356b8","files":["eldstad_taby_lahall_12_9_e77356b8/situationsplan.pdf", ...]}
```

(d) `vagg_bak_finns=ja` extra → 200 (ignoreras, aldrig 500):

```
P2D_STATUS: 200
```

Punkt 3 (serverad HTML + JS, fastighetssok):

```
P3_HTML_eld_map_in_eldp1: True
P3_HTML_eld_bygg_grid_in_eldp1: True
P3_HTML_eld_antal_van_in_eldp1: True
P3_HTML_eldp1_len: 6032
P3_HTML_ingen_eld_cv_bldg: True
P3_HTML_utanp_tag: <input type='radio' name='rokkanal' value='utanpaliggande' disabled>
P3_HTML_utanpaliggande_disabled: True
P3_HTML_kommer_snart: True
P3_HTML_zooma_ut: True
P3_ELD_JS_STATUS: 200
P3_ELD_JS_HAR_INNERVAGG_SIDOR: True
P3_ELD_JS_HAR_VAGG_BAK_FINNS: False
P3_UI_JS_STATUS: 200
P3_UI_JS_KOMMA_KOLON_RADER: ["if (!seenKolon) { ut += ':'; seenKolon = true; continue; }"]
P3_UI_JS_HAR_NUMMERFILTRERA: True
P3_FAST_0160_STATUS: 200
P3_FAST_0160_BYGG: 20
P3_FAST_0162_STATUS: 200
P3_FAST_0162_BYGG: 9
```

Punkt 4 (preflight): `python3 -m scripts.chrome_preflight` fick TimeoutError på alla sex försök mot https://example.com/ (6/6 varianter × 2 omgångar), avslutade med exit 1. **AVVIKELSE enligt specen ("Faller preflighten: AVVIKELSE for punkt 4, ingen e2e."). E2E för fem kommuner har alltså inte körts.**

```
variant=ny_profil omg=1 status=None ms=31460 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.
variant=no_proxy omg=1 status=None ms=31310 fel=TimeoutError
variant=default omg=1 status=None ms=31190 fel=TimeoutError
variant=ny_profil omg=2 status=None ms=31586 fel=TimeoutError
variant=no_proxy omg=2 status=None ms=31201 fel=TimeoutError
variant=default omg=2 status=None ms=31172 fel=TimeoutError
FEL: ingen variant lyckades
```

Egna hjälpskript: output/e2e_prod_359/ez_requests.py (punkt 1-3), output/e2e_prod_359/zip_a.zip, zip_b.zip, planritning_a.txt, planritning_b.txt, index.html, ez_requests.log, fallna_tider.txt.

Status: AVVIKELSE (p2c: 200 i stället för 400; p4: preflight timade ut).

## FA — dokumenten (COMMITS)

STATUS.md: session 359 överst med beskrivning av 353-356 markerade som deployade, serverloggens tre tal, sviten 2979/5. Senast uppdaterad = 2026-11-01 (session 359). Session 355 flyttad överst till docs/status_arkiv.md. CLAUDE.md: raden `Produktion kör commit ... sedan 2026-10-31 (session 350)` uppdaterad från `c07a90d` till `31a1a7b`.

Storlekar efter uppdatering:

```
29994 CLAUDE.md
16571 STATUS.md
```

Commit och push:

```
[main f1ee19f] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 19 insertions(+), 12 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   31a1a7b..f1ee19f  main -> main
```

Server git pull (FA-kommandot):

```
Updating 31a1a7b..f1ee19f
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 20 +++++++++-----------
 docs/status_arkiv.md |  9 +++++++++
 3 files changed, 19 insertions(+), 12 deletions(-)
From https://github.com/MaxWallin/StartKlart
   31a1a7b..f1ee19f  main       -> origin/main
```

Status: OK.

## FB — avslut (granska)

pilotklart.py (5/5 PASS):

```
  ✓ 0160 (Täby) LAHÄLL 12:9
  ✓ 0188 (Norrtälje) MARUM 8:32
  ✓ 0162 (Danderyd) MENJA 6
  ✓ 0117 (Österåker) MARGRETELUND 13:4
  ✓ 0115 (Vallentuna) HACKSTA 1:14
Totalt: 5/5 PASS
```

sok_personnummer.py:

```
Inga personnummer hittade.
```

kontrollera_integritet.py:

```
RESULTAT: OK
```

spegla_docs.py och cat output/docs/git_log.txt:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
f1ee19f docs: uppdatera CLAUDE.md och STATUS.md
31a1a7b test(session358): fyra tester foljer nya steg 1
b408af2 feat(session356): ett omrade och en innervaggsfraga
cfe4e1d feat(session355): steg 3 innerlinje pilar klickzoom
69833c5 feat(session354): byggnadsval med karta i steg 1
a7e6577 feat(session353): justeringar del A
```

bash scripts/server.sh status + port 8000:

```
stoppad
lsof -nP -iTCP:8000: (ingen rad, port fri)
```

python3 scripts/granska.py --session 359 --bas dc9f2fe:

```
SKREV /Users/max/StartKlart/output/granskning/359.md
```

Fallna kommandon under ## FALLNA KOMMANDON i output/granskning/359.md (53 unika tidsstämplar, totalt 199 rader — äldre skript 351 + redan avslutade sessioner 353-358, inga rör den här sessionens 359-körning som gick igenom alla steg):

```
2026-10-31T16:40:38Z
2026-10-31T16:42:13Z
2026-10-31T16:45:04Z
2026-10-31T16:46:21Z
2026-10-31T16:53:29Z
2026-10-31T16:53:52Z
2026-10-31T16:54:44Z
2026-10-31T16:56:09Z
2026-10-31T16:59:34Z
2026-10-31T17:10:50Z
2026-11-01T08:05:05Z
2026-11-01T08:10:16Z
2026-11-01T08:19:39Z
2026-11-01T08:38:44Z
2026-11-01T08:56:10Z
2026-11-01T08:58:07Z
2026-11-01T09:01:33Z
2026-11-01T09:18:10Z
2026-11-01T09:25:07Z
2026-11-01T09:26:30Z
2026-11-01T09:28:22Z
2026-11-01T09:29:54Z
2026-11-01T09:31:04Z
2026-11-01T09:35:01Z
2026-11-01T10:42:18Z
2026-11-01T10:44:57Z
2026-11-01T10:48:37Z
2026-11-01T10:52:44Z
2026-11-01T10:57:23Z
2026-11-01T11:17:30Z
2026-11-01T11:18:40Z
2026-11-01T11:19:29Z
2026-11-01T11:23:39Z
2026-11-01T11:24:41Z
2026-11-01T11:30:36Z
2026-11-01T11:54:07Z
2026-11-01T12:12:03Z
2026-11-01T12:22:53Z
2026-11-01T12:24:08Z
2026-11-01T12:41:43Z
2026-11-01T12:51:32Z
2026-11-01T12:57:25Z
2026-11-01T13:12:49Z
2026-11-01T13:13:42Z
2026-11-01T13:15:26Z
2026-11-01T13:40:49Z
2026-11-01T13:42:43Z
2026-11-01T13:43:47Z
2026-11-01T14:27:12Z
2026-11-01T14:35:50Z
2026-11-01T14:54:55Z
2026-11-01T15:30:16Z
2026-11-01T15:40:13Z
```

Status: OK.

## Förslag

1. **Fallbart `/api/eldstad/produkter`-API för rokror_diameter_mm**: Flödet "produkt_id från katalog + utelämna rokror" ger 200 även för icke-0188-kommuner eftersom `valj_basta_dop` kan ersätta produkten med en EN 13229-variant som har rokror i registret. Antingen (a) förtydliga spec-tester så att P2C använder en produkt vars alla syskon saknar rokror, eller (b) flytta 400-regeln utanför if-grenen så den löser även post-ersättning. Nytta: ensa testbarhet; risk: ingen regressionsrisk om vi gör (a).

2. **chrome_preflight-mod för offline-miljöer**: Preflighten kräver https://example.com — i isolerad eller DNS-begränsad miljö spärras hela e2e-steget. Lägg till `--url http://localhost:<port>/health` eller gör preflight valfri när `OFFLINE=1`. Nytta: möjliggör skarp e2e mot startklart.ai även när example.com inte går att nå; risk: ingen (fallbacken rör inte TLS eller systemkonfig).

3. **Dedup av tidsstämplar i FALLNA KOMMANDON**: `scripts/granska.py` returnerar samma tidsstämpel upp till 4 ggr över arkivloggar och roterad `k.log`; rapportens tidslista blir oöverskådlig. Lägg till `sorted(set(...))` innan utskrift i FALLNA KOMMANDON-sektionen (ändring på max 2 rader). Nytta: tydligare rapport; risk: ingen för granska.py-tester.

HEAD lokalt: f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
origin/main: f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
VPS: f1ee19f (git pull i FA: `Updating 31a1a7b..f1ee19f`)
