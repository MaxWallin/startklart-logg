# Session 498 — Deploy av 492-497b (requests, inget mejl, ingen webblasare)

Specfil: `output/spec/498_deploy_492_497b.md` (4482 B).
Max B-498 Godkanns 2026-11-11 19:10. Start 19:27 CET (inom 07:00-22:30).

## ZB — forkontroll

Status: OK.

Kon:
```
output/ko/490d: AVBRUTEN (commit 55b0830 i git log)
output/ko/490f: AVBRUTEN (commit ce17db8 i git log)
output/ko/493:  KLAR
output/ko/495:  KLAR
output/ko/496:  KLAR
output/ko/496b: AVBRUTEN (commit ce2143b i git log)
output/ko/497b: KLAR
```

Beslutslogg (rader med '<id> granskad'):
```
rad 266: 490d granskad
rad 267: 490f granskad
rad 270: 493 granskad
rad 275: 495 granskad
rad 276: 496 granskad
rad 277: 496b granskad
rad 280: 497b granskad
```

`git log --oneline 888befc..HEAD`:
```
1005343 regelnamn ur kallan (session 497b)
ce2143b etiketter och not utan linjer genom texten (session 496b)
ab22cc1 samma cc i fasadsteg som i PDF + not for skorsten under nock (session 496)
97a8a9d docs: kartlaggning cc-avstand fasadsteg vs PDF (session 495)
1b24eae docs: klicktest i produktion (session 494)
46a94a3 docs: uppdatera CLAUDE.md och STATUS.md
a72dbe1 docs: klicktest i produktion (session 492)
ce17db8 490f: NVI 3000 T450 + Combi innerdiameter 125 mm, verifierad igen (2 rader)
55b0830 490d: NVI 3000 T450 + Combi till kandidat (2 rader)
```
Alla commits tillhor 490d-497b eller ar `docs:`.

`git diff --stat 888befc..HEAD -- startklart/ static/ data/ scripts/hooks/ migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore`:
```
 startklart/generators/fasadritning.py | 109 ++++++++++++++++++++++++++++++----
 startklart/routes/eldstad.py          |  39 +++++++-----
 startklart/rules/nvi3000.py           |   9 +++
 3 files changed, 130 insertions(+), 27 deletions(-)
```
Diff mot `migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/`: tom.

Sviten `bash scripts/svit.sh 498`:
```
3669 passed, 9 skipped, 51 warnings in 1480.20s (0:24:40)
FAS A RESULTAT: passed=3669 failed=0 errors=0 skipped=9
16 passed in 59.98s
FAS B1 RESULTAT: passed=16 failed=0 errors=0 skipped=0
2 passed in 9.21s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=18 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3687 failed=0 errors=0 skipped=9
```
passed (3687) >= trosk 3686: OK. errors=0 OK. skipped=9 <= 10 OK. failed=0 OK.

-rs-rader (SKIPPED):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Nyckelord: passed.

## ZC — deploy

Status: OK.

Serverns HEAD fore:
```
888befc
```

Serverloggens tre tal:
```
discarding closed connection: 0
DB-fel pa forsta forsok: 0
/api/generate/eldstad.* 503: 0
```

Diskutrymme `df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   26G   11G  71% /
```
11G > 3G OK.

Tag + bygge:
```
docker tag startklart-web:latest startklart-web:fore498
From https://github.com/MaxWallin/StartKlart
   888befc..1005343  main       -> origin/main
Updating 888befc..1005343
Fast-forward
 18 files changed, 1608 insertions(+), 73 deletions(-)
...
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
 Container startklart-web-1  Started

real	0m9.761s
user	0m0.329s
sys	0m0.153s
1005343
```
HEAD efter: `1005343` = lokal HEAD.

Python i containern:
```
Python 3.12.16
```

`ls data/regler docs/regler static/img` i containern:
```
data/regler:
_sparrar
kontrollplan_eldstad.json
pbf_6_1_anmalan_eldstad.json
pbf_6_1_anmalan_rivning.json
pbl_9_34_grans.json
rivningsregler.json
skorsten_genomforing.json
skorstenshojd_nvi3000.json

docs/regler:
kallor
kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorsten_genomforing.md
skorstenshojd_nvi3000.md

static/img:
skorstenshojd_branschstandard.svg
takform
```
Alla 6 regelfilerna (som 491) + `skorstenshojd_branschstandard.svg` finns.

`migrate.py --dry-run`:
```
Inga okorda migrationer.
```

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"`:
```
0
```

Nyckelord: migrations.

## ZD — kontroll efter deploy

Status: OK.

(1) Grundlast och auth:
```
/health: 200 {"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
GET /: 200 (pilotkod i html = 1 traff)
POST /api/pilot/kod FELFELFEL: 401 {"fel":"fel kod"}
POST /api/generate/eldstad utan cookie: 401
```

(2) robots.txt + CORS:
```
GET /robots.txt: 200 text/plain; charset=utf-8
body = "User-agent: *\nDisallow: /\n" (26 B)
OPTIONS /health Origin=https://startklart.ai: 200
  access-control-allow-origin: https://startklart.ai
OPTIONS /health Origin=https://evil.example: 400
  (ingen access-control-allow-origin-header)
```

(3a) 0160 LAHALL 12:9 invandig, oklampad placering `(10.34, 1.71)` nara SO-hornet (samma som 494):
```
POST /api/eldstad/fasad_forhandsvisning -> meta.avstand_cc_nock_m = 3.66
varmup POST /api/generate/eldstad: 200 (4.41s)
matning POST /api/generate/eldstad: 200 (4.09s)
zip-medlemmar: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf,
               4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf, kundguide.pdf

3_Fasadritning.pdf text:
  'Fasad mot öster (långsida) (A)'      OK
  'Avstånd cc skorsten–nock 3,66 m'     OK (diff 0.0000 m mot preview, tolerans 0,01 m)
  'Skorstenen under nock 0,54 m (se not 1)'  OK
  'Not 1: Skorstenen under nock 0,54 m. Tillåtet enligt branschstandard
   (NVI 3000, fall 2): avstånd skorsten–nock 3,66 m (minst 2,3 m) och
   taklutning 27° (över 25°) ger krav minst 1,2 m över taktäckningen.'  OK
  'över nock -' saknas               OK
```

PNG `3_Fasadritning.png` (120 dpi, pymupdf) last av Claude:
- Textblocket uppe till hoger har `Skorsten / Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen / Avstånd cc skorsten–nock 3,66 m / Not 1: Skorstenen under nock 0,54 m. Tillåtet enligt branschstandard (NVI 3000, fall 2): avstånd skorsten–nock 3,66 m (minst 2,3 m) och taklutning 27° (över 25°) ger krav minst 1,2 m över taktäckningen.` Inga radbrytningar mellan tal och enhet (`3,66 m`, `2,3 m`, `0,54 m`, `27°`, `1,2 m` halls ihop). `NVI 3000` halls ihop.
- Vanstra vyn `Fasad mot oster (langsida) (A)` med skorstenen i vanstra delen av langsidan, lodrata etiketterna `Vagg 2,70 m`, `Nock 4,92 m`, `Skorstenens topp 4,38 m`, `Skorstenen under nock 0,54 m (se not 1)` — inga ritade linjer korsar textsegment.
- Hogra vyn `Fasad mot soder (gavel) (B)` med skorsten pa hoger halvan (oster), lodrata etiketter som vanster plus `Skorsten over takbelaggning 1,20 m`, och horisontellt streckat cc-matt `Avstand cc skorsten–nock 3,66 m` fran skorsten till nock (slutar vid skorstenen utan att korsa text).
- Planskiss 1:200 med N uppat, A-pil mot oster (hoger), B-pil mot soder (ner), eldstadspunkten (svart kvadrat) i SO-hornet.

(3b) Kontrollplan `5_Kontrollplan.pdf`:
```
'Vedspisar' saknas                                                  OK
'Åkersberga' / 'Akersberga' saknas                                   OK
'Källa: Kontrollplan enligt Boverkets nya byggregler' finns          OK
'NVI 3000' finns i 3_Fasadritning.pdf                                OK
```

(3c) `/health`-polling parallellt med genereringen:
```
7 /health-svar; min=0.133s max=0.452s (varmup)
7 /health-svar; min=0.131s max=0.426s (matning)
alla < 1,5 s                                                         OK
```

Nyckelord: e2e_prod_498.

## ZE — dokumenten

Status: OK.

CLAUDE.md:
```
- **Produktion kör commit `1005343` sedan 2026-11-11 (session 498)** med `KUNDFLODE=1` ...
```
(fore: `150a86c`/session 491)

STATUS.md: `Senast uppdaterad` -> session 498, Nasta item 1 bullet uppdaterad till `1005343`/498 med 492-497b-beskrivning, ny rubrik `## Session 498` overst, 496 flyttad till `docs/status_arkiv.md`.

Storlekar:
```
STATUS.md  17288 B (gransen 20000)
CLAUDE.md   8607 B (gransen 30000)
```

Commit + push:
```
[main 83b9bde] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 11 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   1005343..83b9bde  main -> main
```

Server `git pull`:
```
Updating 1005343..83b9bde
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 22 ++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 21 insertions(+), 11 deletions(-)
```

Nyckelord: COMMITS.

## ZF — avslut

Status: OK.

`python3 scripts/pilotklart.py`:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

`python3 scripts/sok_personnummer.py`:
```
Inga personnummer hittade.
```

`python3 scripts/kontrollera_integritet.py`:
```
Schiedel PERMETER 25 DN (80-700) Bet.5 reg='009-DOP-2018-06-04' parser=None
Schiedel PERMETER 25 DN (80-300) Bet.6 reg='009-DOP-2018-06-04' parser=None
Schiedel PERMETER 25 DN (80-300) Bet.7 reg='009-DOP-2018-06-04' parser=None

RESULTAT: 2 FEL
```
AVVIKELSE: 2 FEL - samma `DoP-nr-format NVI/Permeter 25`-restpost som 490d/490f (noterad som kand rest i beslutsloggen). Infordes inte av denna deploy; diff 888befc..HEAD rorde inte data/produkter.

`python3 scripts/spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`cat output/docs/git_log.txt` (10 senaste):
```
a72dbe1 docs: klicktest i produktion (session 492)
ce17db8 490f: NVI 3000 T450 + Combi innerdiameter 125 mm, verifierad igen (2 rader)
55b0830 490d: NVI 3000 T450 + Combi till kandidat (2 rader)
888befc docs: uppdatera CLAUDE.md och STATUS.md
150a86c 490c: Permeter 25 Bet.1-4/6/7 till kandidat (6 rader)
...
```
(spegel togs fore ZE-commiten; nytt `git_log.txt` far nasta spegling)

`bash scripts/server.sh status`:
```
stoppad
```

`python3 scripts/granska.py --session 498 --bas 888befc`:
```
SKREV /Users/max/StartKlart/output/granskning/498.md
```

Nyckelord: granska.

## Forslag

- 490f `_` rest `DoP-nr-format NVI/Permeter 25`: `kontrollera_integritet.py` faller fortsatt pa 2-3 Permeter 25 Bet.5/6/7 pga `parser=None`. Bor ha ett eget utkast/session som ratter parser (ingen deploy-paverkan — produkterna ar kandidat/verifierad enligt tidigare session).
- `output/docs/git_log.txt` speglades FORE docs-commiten (83b9bde) i ZE. Nasta spegling tar med den.

## Slutstatus

HEAD lokalt: `83b9bdee3dbdf9f66a05b4d39624c698c0e0003d`
HEAD origin/main: `83b9bdee3dbdf9f66a05b4d39624c698c0e0003d`
HEAD VPS (ur ZE git pull): `83b9bde` (Updating 1005343..83b9bde Fast-forward)
