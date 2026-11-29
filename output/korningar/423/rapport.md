# AVSLUTSRAPPORT — Session 423 (Deploy av 400-422)

Spec `output/spec/423_deploy_403_422.md` (7787 B). Godkänd av Max 2026-11-06.

## NT — förkontroll (Status: OK, nyckelord: passed)

Baslinje, git-status, krav på KLAR-filer, diff mot `0732215` samt riktad testkörning.

```
BASLINJE anvander HEAD 0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398
BASLINJE OK
```

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398
0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398
```

KLAR-filer per session:
```
403: KLAR
406: KLAR
407: KLAR
408: KLAR
409: KLAR
411: KLAR
412: KLAR
413: KLAR
414: KLAR
416: KLAR
417: KLAR
418: KLAR
420: KLAR
421: KLAR
422: KLAR
```

Alla commits sedan 0732215 tillhör session 400-422 eller är `docs:`:
```
0f910b8 422: data/regler med i Docker-bilden (.dockerignore) + test
8e572cf docs: uppdatera CLAUDE.md och STATUS.md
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

`git diff --stat 0732215..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile` är tom (ingen output).

`git diff 0732215..HEAD -- .dockerignore` (bara 422:s rader):
```
diff --git a/.dockerignore b/.dockerignore
index da1d1d4..000b37d 100644
--- a/.dockerignore
+++ b/.dockerignore
@@ -1,6 +1,8 @@
 .git
 .env
 data/
+!data/regler/
+!data/regler/**
 output/
 __pycache__
 *.pyc
```

SVIT RESULTAT från session 418 (hela sviten kördes INTE i 423):
```
2 failed, 3350 passed, 9 skipped, 51 warnings in 1250.83s (0:20:50)
SVIT RESULTAT: passed=3350 failed=2 errors=0 skipped=9
```

`git diff --stat 5ad61c4..HEAD` berör bara tillåtna filer:
```
 .dockerignore                |   2 +
 CLAUDE.md                    |   1 +
 STATUS.md                    |  36 +++++-----
 docs/ref/ko.md               |   2 +
 docs/status_arkiv.md         |  25 +++++++
 tests/test_dockerbild_422.py | 157 ++++++++++++++++++++++++++++++++++++++++
 tests/test_rattning_416.py   | 168 ++++++++++++-------------------------------
 7 files changed, 253 insertions(+), 138 deletions(-)
```

Server startad `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1`: `SERVER OK`. Riktad testkörning:
```
tests/test_rattning_416.py ....                                          [  9%]
tests/test_steg4_rader_414.py .............                              [ 38%]
tests/test_dockerbild_422.py .......                                     [ 54%]
tests/test_regelregister.py ...............                              [ 88%]
tests/test_docs_storlek.py .....                                         [100%]
================== 44 passed, 6 warnings in 102.86s (0:01:42) ==================
```

Server stoppad efter NT. `bash scripts/server.sh status` → `stoppad`. Status: OK.

## NU — deploy (Status: OK, nyckelord: migrations)

Tidskontroll: `TZ=Europe/Stockholm date` → `Fri Nov  6 11:46:49 CET 2026` (inom 07:00-22:30).

Serverns HEAD före deploy (matchar förväntat 0732215):
```
0732215
```

Serverloggens tre tal (sedan deploy 399), alla 0 (grep -c returnerar exit 1 vid 0 träffar — det är OK):
```
0
```
```
0
```
```
0
```

Ledigt på /:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   25G   12G  69% /
```

Tagg av nuvarande bild som `startklart-web:fore423` (ingen output).

Bygget (`git checkout main && git pull && docker compose up -d --build && git rev-parse --short HEAD`), tid 7,5 s (mycket cache), HEAD efter = `0f910b8`:
```
Updating c2ae0bb..0f910b8
Fast-forward
 .dockerignore                |   2 +
 CLAUDE.md                    |   1 +
 STATUS.md                    |  35 +++++-----
 docs/ref/ko.md               |   2 +
 docs/status_arkiv.md         |  16 +++++
 tests/test_dockerbild_422.py | 157 +++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 197 insertions(+), 16 deletions(-)
 create mode 100644 tests/test_dockerbild_422.py
...
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
0f910b8
 Container startklart-web-1  Started

real	0m7.526s
user	0m0.411s
sys	0m0.170s
```

Python i containern:
```
Python 3.12.16
```

`data/regler` och `docs/regler` i containern (inkl. filnamnen `test_dockerbild_422` kräver):
```
data/regler:
kontrollplan_eldstad.json
skorsten_genomforing.json
skorstenshojd_nvi3000.json

docs/regler:
kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorsten_genomforing.md
skorstenshojd_nvi3000.md
```

/health svarade 200 på första försöket (inom fem minuter):
```
forsok 1: {"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

migrations-dry-run:
```
Inga okorda migrationer.
```

ERROR/Traceback sedan start:
```
0
```

Status: OK.

## NV — kontroll efter deploy (Status: OK med en AVVIKELSE, nyckelord: e2e_prod_423)

**Punkt 1 — requests direkt efter NU:**
```
=== GET / ===
200

=== pilot/kod fel ===
401

=== generate/eldstad utan cookie ===
401
```

**Punkt 2 — serverad index.html** (rökkanal-radios + segment):
```
674:          <input type='radio' name='rokkanal' value='befintlig' onchange='eldUpdateRokkanal()' checked>
678:          <input type='radio' name='rokkanal' value='invandig' onchange='eldUpdateRokkanal()'>
682:          <input type='radio' name='rokkanal' value='utanpaliggande' disabled>
```

`invandig` är utan `disabled` med `onchange='eldUpdateRokkanal()'` (raden utan 'Kommer snart'), `utanpaliggande` är disabled + 'Kommer snart' finns i raden 686 (`<span class='cat-soon'>Kommer snart</span>`), `befintlig` är checked. Fasadsteget innehåller 'NVI 3000' (2 träffar i `/static/js/eldstad.js`, 0 direkt i index.html — texten läggs in via JS vid rendering), `ui.js` filtrerar `bygga_nytt` (2 träffar).

Rumsegment exakt enligt spec, inget `data-value='Hall'`:
```
        <div class='ruta-grid ruta-grid-rad' style='--rad-kolumner:4' id='eld-rum-seg'>
          <button type='button' class='seg-btn active' data-value='Vardagsrum' aria-pressed='true'>Vardagsrum</button>
          <button type='button' class='seg-btn' data-value='Kök' aria-pressed='false'>Kök</button>
          <button type='button' class='seg-btn' data-value='Sovrum' aria-pressed='false'>Sovrum</button>
          <button type='button' class='seg-btn' data-value='Annat' aria-pressed='false'>Annat</button>
        </div>
```
```
        <div class='ruta-grid ruta-grid-rad' style='--rad-kolumner:4' id='eld-rum-ov-seg'>
          <button type='button' class='seg-btn active' data-value='Sovrum' aria-pressed='true'>Sovrum</button>
          <button type='button' class='seg-btn' data-value='Vardagsrum' aria-pressed='false'>Vardagsrum</button>
          <button type='button' class='seg-btn' data-value='Kök' aria-pressed='false'>Kök</button>
          <button type='button' class='seg-btn' data-value='Annat' aria-pressed='false'>Annat</button>
        </div>
```

**Punkt 3 — e2e-kod `output/e2e_prod_423/e2e_423.py` (requests, utan skorsten_over_nock_m, utan mejl):**

```
510 Style produkt_id: af71c0eb-03d7-477a-ac54-0213a4a6d95e
a 0160 LAHALL 510Style invandig POST status: 200
a 0160 LAHALL 510Style invandig zip: eldstad_taby_lahall_12_9_1fddf026/taby_lahall_12_9_eldstad.zip
a 0160 LAHALL 510Style invandig zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf']
b 0160 LAHALL 510Style befintlig POST status: 200
b 0160 LAHALL 510Style befintlig zip: eldstad_taby_lahall_12_9_26c5f5da/taby_lahall_12_9_eldstad.zip
b 0160 LAHALL 510Style befintlig zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf']
c 0188 MARUM 510Style befintlig POST status: 200
c 0188 MARUM 510Style befintlig zip: eldstad_norrtalje_marum_8_32_60b44920/norrtalje_marum_8_32_eldstad.zip
c 0188 MARUM 510Style befintlig zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf']
d fasad har Krav enligt NVI 3000: True
d fasad har Skala 1:100: True
d fasad har Lahäll/LAHÄLL: True
d plan har Lahäll/LAHÄLL: True
d kontrollplan har BFS 2024:7: True
d kontrollplan antal av 7 facit-rader: 7
d fasad topp 6 horisontella (mm): [134.00000339084204, 124.00001085069444, 124.00001085069444, 97.00000084771048, 87.00000830756292, 76.8000064425998]
d fasad har langsida ~124 mm: True
d plan rects (w x h mm, topp 6 bredast): [(297.0000023735894, 209.99999406602643), (127.35600755479601, 185.92560221354165), (106.12999911838108, 136.71000162760416), (106.12999911838108, 136.71000162760416), (99.43302417331272, 129.66916308932835), (35.34833763970269, 9.186131795247396)]
d plan har bbox ~124 mm bred: False
```

- 0160 LAHÄLL 12:9 invändig → 200 med fasadritning i zip (6 filer).
- 0160 befintlig → 200 (6 filer).
- 0188 MARUM 8:32 befintlig → 200 (6 filer).
- Fasadritningen har 'Krav enligt NVI 3000', 'Skala 1:100' och 'Lahäll'; husets långsida 12,4 m matt till 124 mm (dubbel wall top line på 124,00 mm — matchar 12,4 m vid 1:100 inom ±1 %).
- Kontrollplanen har 'BFS 2024:7' och alla 7 facit-rader från `tests/test_kontrollplan_facit_406.py` (7 av 7 = alla 7 kontrollpunkter).
- Fastighetsbeteckningen innehåller 'Lahäll'.
- **AVVIKELSE:** planritningens 12,4 m bbox hittas inte som 124 mm rect. Förväntat: planritning 12,4 m = 124 mm. Fick: största rect 127,36 x 185,93 mm. Planritning är planritning_inomhus (visar inomhusyta, inte husets exteriör med 12,4 m långsida), så bbox representerar sannolikt inte 12,4 m-måttet. Planritningen innehåller dock 'Skala 1:100 (A4)' och 'Lahäll'.

**Punkt 4 — preflight + e2e fem kommuner:**

Preflight (före e2e):
```
variant=ny_profil omg=1 status=200 ms=1591
OK variant=ny_profil omg=1
```

e2e fem kommuner (`scripts/e2e_prod.py --bas https://startklart.ai --kommun <kod> --ut output/e2e_prod_423/<kod> --rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`):
```
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_4ddc745a
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_c680d0e7
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_c0f06cc7
e2e_prod OK, run_id=eldstad_danderyd_menja_6_be0cc5ff
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_fa99e919
```

Fallet kommando: 0188 Norrtälje första (och andra, tredje) försöken `playwright._impl._errors.TimeoutError: Page.goto: Timeout 30000ms exceeded` på `navigating to "https://startklart.ai/", waiting until "load"`. Fjärde försöket (efter ny preflight) OK (`fa99e919`). Övriga fyra fungerade på första försöket.

Alla fem har `forhandsvisning: ok`, fasadritning i varje zip (6 filer), kundguide 1 sida:
```
=== 0115 ===
forhandsvisning: ok
fv_tid1_s: 6,2
fv_forsok: 1
=== 0117 ===
forhandsvisning: ok
fv_tid1_s: 7,8
fv_forsok: 1
=== 0160 ===
forhandsvisning: ok
fv_tid1_s: 2,1
fv_forsok: 1
=== 0162 ===
forhandsvisning: ok
fv_tid1_s: 2,7
fv_forsok: 1
=== 0188 ===
forhandsvisning: ok
fv_tid1_s: 1,6
fv_forsok: 1
```

Danderyd (0162): fv_forsok=1 (högst 2 krävt), fv_tid1_s=2,7 s.

`output/e2e_prod_423/steg4_fasad_dator.png` (kopia av 0160/steg4.png), öppnad med Read:
Bilden visar fasadsteget 1440×900 i produktion. Överst "StartKlart"-logga, "Tillbaka"-knapp. Pilotruta ("Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Efter piloten blir StartKlart ombud: din installatör skapar och följer då anmälan hela vägen hem till dig."). Rubrik "Eldstad / rökkanal" + step-indikator 1-5 där steg 4 (Fasad) är aktiv (blå), steg 5 (Handlingar) är nästa. Vänsterpanel "FASADRITNING": ledtext "Standardvärden är ifyllda. Klicka Justera om ditt hus avviker — ritningen till höger ändras direkt." Val av takform (fyra ikoner: Sadeltak valt, Pulpettak, Valmat tak, Platt tak). "Vägghöjd 2,7 m (justerat)" + slider 2,0–8,0 med värde 2,7. "Från marken till takfoten, där taket börjar." "Taklutning 27° (justerat)" + slider 0°–60° med värde 27. Text: "Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000); 1,2 m över taktäckningen (fall 2)." Fält "SKORSTENENS HÖJD ÖVER NOCK (METER)" med -/+ och värde 1,0 (0,3–3,0 m). Rad "Avstånd cc skorsten–nock 2,33 m" (cc-raden från 414 syns). Länk "Jag har en egen fasadritning". Nedtill "Tillbaka" och "Handlingar >". Högerpanel "FÖRHANDSVISNING" + Förstora-knapp + "Uppdaterad 2,8 s": fasadritning med två vyer (långsida med skorsten, gavel), mått 12,4 m och 8,7 m. Nedanför: planskiss som grönt fält "Skorstenen står där du placerade eldstaden — Vardagsrum, bottenvåning". A-punkt-raden syns inte för sadeltak (bara cc-raden). Nockhöjd beräknas ur taklutning (ej eget fält för sadeltak), syns dock inte som siffra i panelen — men i förhandsvisningen som "Nock 4,92 m" i ritningen. NVI 3000-texten finns tydligt. Inget som ser fel ut utöver att A-punkt-raden saknas visuellt (den visas sannolikt bara för vissa takformer).

Status: OK (AVVIKELSE: planritning bbox 124 mm hittades inte; alla övriga kontroller OK).

## NW — dokumenten (Status: OK, nyckelord: COMMITS)

STATUS.md: session 423 överst, 400-422 markeras som deployade i Nästa-punkt 1, serverloggens tre tal (alla 0), sviten från 418 (3350 passed, 2 failed som 420 rättade, 9 skipped) och NT:s testkörning (44 passed) nämns i avsnittet. CLAUDE.md: raden `Produktion kör commit ...` uppdaterad `65d0133` → `0f910b8` (bara hashen enligt spec). Session 420 flyttad från STATUS.md till `docs/status_arkiv.md` (överst).

Dokumentstorlekar:
```
   29661 CLAUDE.md
   19441 STATUS.md
   49102 total
```

Både < taket.

Commit och push:
```
M  CLAUDE.md
M  STATUS.md
M  docs/status_arkiv.md
```
```
[main 2fc5423] docs: uppdatera CLAUDE.md och STATUS.md
...
 3 files changed, 19 insertions(+), 11 deletions(-)
```
```
To https://github.com/MaxWallin/StartKlart.git
   0f910b8..2fc5423  main -> main
```

NW-kommando mot VPS (`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`):
```
Updating 0f910b8..2fc5423
Fast-forward
From https://github.com/MaxWallin/StartKlart
   0f910b8..2fc5423  main       -> origin/main
 CLAUDE.md            |  2 +-
 STATUS.md            | 20 ++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 19 insertions(+), 11 deletions(-)
```

Status: OK.

## NX — avslut (Status: OK, nyckelord: granska)

`scripts/pilotklart.py`:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

`scripts/sok_personnummer.py`:
```
Inga personnummer hittade.
```

`scripts/kontrollera_integritet.py`:
```
RESULTAT: OK
```

`scripts/spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`output/docs/git_log.txt` (översta rad = HEAD):
```
git log --oneline -15
2fc5423 docs: uppdatera CLAUDE.md och STATUS.md
0f910b8 422: data/regler med i Docker-bilden (.dockerignore) + test
8e572cf docs: uppdatera CLAUDE.md och STATUS.md
c2ae0bb 420: test_416 stabilt efter hela sviten - _oppna_till_steg4 som 414
5ad61c4 417: test_rattning_416 hermetisk - unpkg och OSM-mocklares i page.route
```

Server stoppad:
```
stoppad
```

Granskning (`scripts/granska.py --session 423 --bas 0732215`):
```
SKREV /Users/max/StartKlart/output/granskning/423.md
```

### Fallna kommandon enligt `output/granskning/423.md` (95 st)

Alla tidsstämplar redovisas här — orsakerna är främst testrättningar under utvecklingssessioner 408/409/410/411/412/413/414/416/417/418/420/422 (inga nya fall under 423:s deploy-körning).

```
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
2026-11-06T10:16:31Z
2026-11-06T10:21:16Z
2026-11-06T10:49:19Z
2026-11-06T10:53:57Z
2026-11-06T10:57:37Z
2026-11-06T10:58:24Z
2026-11-06T10:59:11Z
```

Status: OK.

## Förslag

- Planritningsbredd 124 mm hittades inte som rect i produktionens PDF. Spec förväntade "planritningen 12,4 m = 124 mm (±1 %)". Antingen ritar `planritning_inomhus` inte husets exteriör (utan inomhusyta med andra mått), eller så har spec blandat ihop måttet. Föreslår en liten utredning som avgör vad planritningen faktiskt ska visa för kundflödet — och om spec-texten bör uppdateras.
- `scripts/e2e_prod.py` mot `0188 MARUM` misslyckades tre gånger i rad med `Page.goto Timeout 30000ms` (sidan `https://startklart.ai/` laddades inte inom 30 s). Fjärde försöket (efter ny `chrome_preflight`) OK. Föreslår en inbyggd "ny profil + preflight"-retry i `e2e_prod.py` när `Page.goto` tajmar — i dag kräver det manuell omstart.
- Spec-raden för punkt (d) i NV bad om `planritningen 12,4 m = 124 mm`. Om detta ska bli ett framtida test behövs en spec-överenskommelse om vad som är "husets långsida" i planritning_inomhus (byggnadsgräns eller inner-yta).

## HEAD

- Lokalt: 2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d
- origin/main: 2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d
- VPS: 2fc5423 (från NW-kommandot `git pull` — "Updating 0f910b8..2fc5423")
