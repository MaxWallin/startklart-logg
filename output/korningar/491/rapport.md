# Avslutsrapport session 491 — Samlad deploy 484-490b

## XQ — förkontroll
Status: **AVVIKELSE** (1 failed i fas A, grön vid omkörning; alla andra trösklar OK).

DEPLOY_GODKAND finns (`output/ko/491/DEPLOY_GODKAND`). Kön: `484` AVBRUTEN (commit `93cbba4` finns), `488`, `489b`, `490b`, `490c` KLAR. Beslutslogg har raderna '484 granskad' (rad 244), '488 granskad' (252), '489b granskad' (256), '490b granskad' (259).

```
$ bash scripts/k.sh git log --oneline 392bc7f..HEAD
150a86c 490c: Permeter 25 Bet.1-4/6/7 till kandidat (6 rader)
8a061ba 490b: skorstenarnas DoP skrivna till Neon (kandidat i stallet for utkast)
cd342c3 489b: dry-run av DoP-skrivning till Neon + PDF:er till R2
47e5b2d 488: skydd + verktyg: robots.txt, CORS bara startklart.ai, fas B seriell
211d60d docs: uppdatera CLAUDE.md och STATUS.md
c7e7802 487: dry-run av DoP-komplettering (produktbeteckning, G, L, max langd)
f5909a6 docs: uppdatera CLAUDE.md och STATUS.md
27381d3 485: dry-run - fanga PERMETER 25 DoP-nr (No. vs Nr.) och Bet. 5 (O00)
7eed67b 485: dry-run av Premodul- och Schiedel-skorstens-DoP (ingen DB-skrivning)
93cbba4 484: skorstenen ritas dar eldstaden star (narmaste langsida + gavel ur OBB)
```
Alla 10 commits tillhor 484-490c eller `docs:`. OK.

```
$ bash scripts/k.sh git diff --stat 392bc7f..HEAD -- startklart/ static/ data/ scripts/hooks/ migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore
 startklart/generators/fasad_geometri.py | 44 ++++++++++++++++++++++++++++-----
 startklart/generators/fasadritning.py   | 12 ++++-----
 startklart/server.py                    | 15 ++++++++++-
 3 files changed, 58 insertions(+), 13 deletions(-)
```
`migrations/`, `requirements.txt`, `docker-compose.yml`, `Dockerfile`, `.dockerignore`: diff tom. OK.

Svit (`bash scripts/k.sh bash scripts/svit.sh 491`):
```
FAS A RESULTAT: passed=3636 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=16 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=18 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3654 failed=1 errors=0 skipped=9
```
Pytest fas A-slutrad:
```
1 failed, 3636 passed, 9 skipped, 51 warnings in 1411.70s (0:23:31)
```
Pytest fas B1-slutrad (-n 4):
```
16 passed in 59.88s
```
Pytest fas B2-slutrad (-p no:xdist):
```
2 passed in 8.80s
```
-rs-rader (fas A):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```
Trosklar: passed 3654 vs forvantat >= 3618 OK (+36); errors 0 vs <= 0 OK; skipped 9 vs <= 10 OK; failed 1 > 0 -> omkorning.

Omkorning (fallen fil i fas A med lokal server i KUNDFLODE=0-lage som fas A):
```
$ bash scripts/k.sh python3 -m pytest tests/test_etiketter_overlapp_362.py -q -rs -p no:xdist
....                                                                     [100%]
4 passed in 51.19s
```
AVVIKELSE: `tests/test_etiketter_overlapp_362.py::test_iphone_inzoomat_vast_visar_innervagg` foll i parallella sviten (overlapp 'Innervägg' / '< 1 m') men gron vid omkorning utan xdist. Fick XR borja.

Nyckelord: passed.

## XR — deploy
Status: **OK**.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
392bc7f
```
Forvantat 392bc7f, fick 392bc7f. OK.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
0
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
0
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
0
$ bash scripts/k.sh ssh root@89.167.47.25 'df -h /'
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   26G   11G  71% /
```
Serverloggens tre tal: 0 / 0 / 0. Avail 11G > 3G. OK.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore491'
(ingen utdata)
```
```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
...
#11 DONE 4.7s
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
150a86c
 Container startklart-web-1  Started
real 0m8.684s
```
Bygget: 8.684 s. Serverns HEAD efter: `150a86c` = lokal HEAD. OK.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
Python 3.12.16
```
Forvantat 3.12.x, fick 3.12.16. OK.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web ls data/regler docs/regler static/img'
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
Alla 6 regelfiler (`kontrollplan_eldstad`, `pbf_6_1_anmalan_eldstad`, `pbf_6_1_anmalan_rivning`, `rivningsregler`, `skorsten_genomforing`, `skorstenshojd_nvi3000`) + extra `pbl_9_34_grans.json` + `_sparrar` finns. `static/img/skorstenshojd_branschstandard.svg` finns. OK.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
Inga okorda migrationer.
```
OK.

```
$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
0
```
Forvantat 0, fick 0. OK.

Nyckelord: migrations.

## XS — kontroll efter deploy
Status: **OK**.

SELECT i Neon fore XS (`output/e2e_prod_491/select_neon.py`):
```
NVI                  | NVI 3000 T450                            | skorsten   | verifierad
NVI                  | NVI 3000 T450 Combi                      | skorsten   | verifierad
Schiedel             | PERMETER 25 DN (80-300) Bet.1            | skorsten   | kandidat
Schiedel             | PERMETER 25 DN (80-300) Bet.2            | skorsten   | kandidat
Schiedel             | PERMETER 25 DN (80-300) Bet.3            | skorsten   | kandidat
Schiedel             | PERMETER 25 DN (80-300) Bet.4            | skorsten   | kandidat
Schiedel             | PERMETER 25 DN (80-300) Bet.6            | skorsten   | kandidat
Schiedel             | PERMETER 25 DN (80-300) Bet.7            | skorsten   | kandidat
Schiedel             | PERMETER 25 DN (80-700) Bet.5            | skorsten   | kandidat
Schiedel             | PERMETER SMOOTH 130                      | skorsten   | verifierad
Schiedel             | PERMETER SMOOTH 150                      | skorsten   | verifierad
Schiedel             | PERMETER SMOOTH 160                      | skorsten   | verifierad
Schiedel             | PERMETER SMOOTH 180                      | skorsten   | verifierad
Schiedel             | PERMETER SMOOTH 200                      | skorsten   | verifierad
Schiedel             | PERMETER SMOOTH AIR 120                  | skorsten   | kandidat
Schiedel             | PERMETER SMOOTH AIR 130                  | skorsten   | kandidat
Schiedel             | PERMETER SMOOTH AIR 150                  | skorsten   | kandidat
Schiedel             | PERMETER SMOOTH AIR 160                  | skorsten   | kandidat
Schiedel             | PERMETER SMOOTH AIR 180                  | skorsten   | kandidat
Schiedel             | PERMETER SMOOTH AIR 200                  | skorsten   | kandidat
TOTALT 20 rader
```

Punkt 1-2 (`output/e2e_prod_491/xs.py`):
```
=== punkt 1: GET / + /api/pilot/kod fel + /api/generate/eldstad utan cookie ===
GET / -> 200
pilotruta finns i html
POST /api/pilot/kod fel kod -> 401
/api/generate/eldstad utan cookie -> 401

=== punkt 2: robots.txt + CORS OPTIONS /health ===
GET /robots.txt -> 200, Content-Type='text/plain; charset=utf-8'
body=b'User-agent: *\nDisallow: /\n'
OPTIONS /health Origin=startklart.ai -> 200
access-control-allow-origin='https://startklart.ai'
OPTIONS /health Origin=evil.example -> 400
access-control-allow-origin=None
```
Forvantat 401 (ej 500) for fel pilotkod, fick 401. Forvantat exakt `User-agent: *\nDisallow: /\n`, fick exakt det. Forvantat `access-control-allow-origin: https://startklart.ai` for startklart.ai Origin, fick det. Forvantat ingen Allow-Origin for evil.example, fick None. OK.

Punkt 3 (a)+(b)+(d) (`output/e2e_prod_491/xs.py`):
```
=== punkt 3 (a)+(b)+(d) generera 0160 invandig ostra sidan + /health ===
varmup: status=200 tid=9.64s
generering: status=200 tid=4.87s
9 /health-svar; min=0.128s max=0.644s
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf', 'kundguide.pdf']
fasadritning (forsta 500 t): 'Skorsten\nFasad mot öster (långsida) (A)\n...\nFasad mot söder (gavel) (B)\n...'
fasadritning.png skriven
(a) OK: Fasad mot oster + skorsten pa ostra sidan (visuell kontroll via Read)
```
Placement `placement_x=7.30 placement_y=6.84` (0160 LAHALL 12:9 polygon bounds.minx=674206.34, minx+7.30=674213.64; bounds.miny=6591229.24, miny+6.84=6591236.08 — exakt samma ostra plats som `tests/test_skorsten_sida_484.py:97 test_oster_placering_fasad_a_mot_oster_och_skorsten_pa_ost_i_gavel`).

(a) Fasadritning har `Fasad mot \u00f6ster (l\u00e5ngsida) (A)` + `Fasad mot s\u00f6der (gavel) (B)`; ingen `Fasad mot v\u00e4ster`. PNG 120 dpi i `output/e2e_prod_491/fasadritning.png` last av Claude: vanstra vyn `Fasad mot \u00f6ster` har skorsten strax hoger om mitten; hogra vyn `Fasad mot s\u00f6der (gavel)` har skorsten pa hogra halvan = ostra sidan (viewer star soder och tittar norrut, hoger = oster — enligt 484:s kommentar); planskissen har N uppat, A-pilen fran oster mot byggnaden, B-pilen fran soder, eldstadspunkten (svart fyrkant) i byggnadens ostra del. Forvantat 'Fasad mot oster' + skorsten pa ostra sidan, fick exakt det. OK.

(b) Kontrollplanen (ur xs.py-assertions): ingen 'Vedspisar', ingen '\u00c5kersberga', kallraden `K\u00e4lla: Kontrollplan enligt Boverkets nya byggregler` finns, fasadritningen innehaller `NVI 3000`. OK.

(d) 9 /health-svar under genereringen; max 0.644 s. Forvantat < 1.5 s, fick 0.644 s. OK.

Punkt 3 (c) (`output/e2e_prod_491/xs_c.py`):
```
=== varumarke=NVI (2 modeller) ===
 - NVI 3000 T450 | NVI 3000 T450 | EN 1856-1:2009
 - NVI 3000 T450 Combi | NVI 3000 T450 Combi | EN 1856-1:2009
=== varumarke=Schiedel (5 modeller) ===
 - PERMETER SMOOTH 130 | PERMETER SMOOTH 130 | EN 1856-1:2009
 - PERMETER SMOOTH 150 | PERMETER SMOOTH 150 | EN 1856-1:2009
 - PERMETER SMOOTH 160 | PERMETER SMOOTH 160 | EN 1856-1:2009
 - PERMETER SMOOTH 180 | PERMETER SMOOTH 180 | EN 1856-1:2009
 - PERMETER SMOOTH 200 | PERMETER SMOOTH 200 | EN 1856-1:2009
(c) OK
```
Forvantat: NVI 3000 T450 + Combi finns (verifierade i Neon). Fick: bada finns. OK. Forvantat: Permeter 25 Bet.1-4/6/7 + Bet.5 + Smooth AIR 120-200 INTE i registret (kandidat i Neon). Fick: ingen `PERMETER 25`, ingen `Bet.`, ingen `SMOOTH AIR` i Schiedel-listan. OK.

Ingen Playwright/Chrome mot produktionen i denna session (per spec). Ingen Playwright-slutrad.

Nyckelord: e2e_prod_491.

## XT — dokumenten
Status: **OK**.

CLAUDE.md: `Produktion kor commit 20dafb5 sedan 2026-11-10 (session 483)` -> `Produktion kor commit 150a86c sedan 2026-11-11 (session 491)`.

STATUS.md: rubrik Session 491 (2026-11-11) overst med XQ-XU-rader; Nasta-raden uppdaterad till `150a86c sedan 2026-11-11 (session 491; samlad deploy av 484-490b: ...)`; Senast uppdaterad `(session 491)`. Session 489b flyttad till `docs/status_arkiv.md` overst. Nya storlekar: STATUS.md 16766 B (<20000), CLAUDE.md 8607 B (<30000).

```
$ bash scripts/k.sh git add CLAUDE.md STATUS.md docs/status_arkiv.md && bash scripts/k.sh git commit -m 'docs: uppdatera CLAUDE.md och STATUS.md'
[main 888befc] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 11 deletions(-)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   150a86c..888befc  main -> main

$ bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating 150a86c..888befc
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 22 ++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 21 insertions(+), 11 deletions(-)
```
Nyckelord: COMMITS.

## XU — avslut
Status: **OK**.

```
$ bash scripts/k.sh python3 scripts/granska.py --session 491 --bas 392bc7f
SKREV /Users/max/StartKlart/output/granskning/491.md
```
Server stoppad:
```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```
Nyckelord: granska.

## Förslag
- Testet `tests/test_etiketter_overlapp_362.py::test_iphone_inzoomat_vast_visar_innervagg` ar kant instabilt under parallell svit (xdist, gw2 darwin). Varde att se over om det ska flyttas till svit_kundflode.txt (seriellt i fas B) eller markeras som re-run-tolerant for att undvika falska SVIT STOPP. Reproducerade sig INTE i seriell omkorning — sannolikt race med nagon annan test mot /eld-innerv-label-geometri.
- Session 492 (Playwright-smoke i produktion) borjar efter omstart av Macen enligt 2026-11-11 07:20-overenskommelsen.
- 3 kvarvarande FEL i `kontrollera_integritet.py` (fran 490b/490c) var ratt sparade som backlog: NVI 3000 T450/Combi saknar `rokror_diameter_mm`, Smooth AIR `kandidat borde vara verifierad` (omvardera_status --apply far inte koras), NVI DoP-nr-format. Inget akut.

## HEAD lokalt / origin / VPS
- HEAD lokalt: `888befc`
- origin/main: `888befc`
- VPS (git pull i XT): `Updating 150a86c..888befc  Fast-forward` -> `888befc`
