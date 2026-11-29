# Session 554 — rapport

Spec: `output/spec/554_deploy_matpunkt_amne.md` (6337 B, verifierat med `wc -c`).
Max 2026-11-16 'Godkanns' (DEPLOY_GODKAND).

## AHX — forkontroll (OK, 1 AVVIKELSE)

Ko-status:
```
/Users/max/StartKlart/output/ko/545/: DEPLOY_GODKAND.anvand KLAR KOR PAGAR fortsatt.md prompt.md
/Users/max/StartKlart/output/ko/548/: KLAR KOR PAGAR fortsatt.md prompt.md
```

548-rapporten sista raden: `SAMLAT: OK` (verifierat med `tail -40`).

V (VPS-HEAD ur `output/korningar/545/rapport.md`, raden "VPS") = `2c43388`.

`git log 2c43388..HEAD` lokalt fore docs-commit:
```
f464df3 docs: uppdatera CLAUDE.md och STATUS.md
d2999c4 553: svit.sh fas B och server.sh satter MEJL_TRANSPORT=mock default nar KUNDFLODE=1
d6aad67 551: vack Neon fore server.sh/svit.sh startar servern
9423e96 docs: uppdatera CLAUDE.md och STATUS.md
09d6e49 548: matpunkt = verklig bredd + kundmejlets amne med fastighet
63ad66a docs: uppdatera CLAUDE.md och STATUS.md
```
Varje commit tillhor 548/551/553 eller `docs:`. (546/547 har bara docs som redan ar i basen.)

`git diff --stat 2c43388..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`:
```
(tomt)
```

Hela sviten med `bash scripts/svit.sh 554`:
```
FAS A RESULTAT: passed=3840 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=73 failed=1 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=75 failed=1 errors=0 skipped=0
SVIT RESULTAT: passed=3915 failed=1 errors=0 skipped=9
```
Fas B-serverns MEJL_TRANSPORT=mock (bekraftat av `scripts/svit.sh:155` som satter `MEJL_TRANSPORT="${MEJL_TRANSPORT:-mock}" bash scripts/server.sh start KUNDFLODE=1`; server.sh:58 lagger pa `MEJL_TRANSPORT=mock` nar KUNDFLODE=1 och ingen explicit transport).

Skipped-rader (9 st):
```
SKIPPED [4] tests/test_pdf_layout_370.py:260: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

AVVIKELSE: 1 fallet test i Fas B1 (ligger utanfor undantagslistan). `tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`:
```
E       AssertionError: {'aktivt_steg': 'eldp4f', 'dolt_text': '1,0', 'rad_text': 'Beräknas när eldstaden är placerad.', 'reglage': '1', ...}
E       assert ('Beräknas när eldstaden är placerad.' and 'taktäckningen' in 'Beräknas när eldstaden är placerad.')
```
Omkorning per spec-regeln `failed > 0`:
```
3 passed in 55.95s
```
Gick gront pa omkorning, forblir AVVIKELSE (flaky Playwright/timing). STOPP-regler (1)-(4) uppfyllda: errors=0, skipped=9 (<10), passed=3915 (>3890), failed=1 (omkord gront).

Obligatoriska KUNDFLODE-filer kord separat (`bash scripts/server.sh start KUNDFLODE=1`; servern fick da default MEJL_TRANSPORT=mock):
```
256 passed, 4 skipped, 24 warnings in 255.67s (0:04:15)
```
(519/529/528b/531/532/533/537/538/522/8 filer fran 539/370/541/541_playwright/542/544/546/408/496/548.)

Lokal serverlogg: 0 riktiga mejl (`grep -c -E "^sent|smtp|skickar|skickat|MEJL skickat" logs/server.log` = 0).

**passed = 3915, jamfort med 3890: +25. Nyckelord: passed.**

## AHY — deploy (OK, 1 AVVIKELSE)

Serverns HEAD fore (AHY1):
```
2c43388
```
= V (matchar).

Serverlogg-tal (AHY2-4), `docker compose logs web | grep -c ...`:
```
discarding closed connection = 0
DB-fel pa forsta forsok     = 0
/api/generate/eldstad.* 503  = 0
```

`df -h /` (AHY5):
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   27G  9.4G  74% /
```

Env fore bygget (AHY6):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
MEJL_TRANSPORT ≠ mock, krav uppfyllt.

Volym-check (AHY7):
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE: ingen bestandig volym for `output/kund_lankar/` eller korningsmapparna (kand sedan 536c). Inte STOPP.

Tag (AHY8): `docker tag startklart-web:latest startklart-web:fore554` (exit=0).

Build+deploy (AHY9):
```
Updating 2c43388..f464df3
Fast-forward
 STATUS.md                             | 118 +++++++++------------
 docs/status_arkiv.md                  |  98 ++++++++++++++++++
 scripts/server.sh                     |  17 ++-
 scripts/svit.sh                       |  11 +-
 scripts/svit_kundflode.txt            |   2 +
 scripts/vack_neon.py                  |  42 ++++++++
 startklart/generators/fasadritning.py |   8 +-
 startklart/routes/eldstad.py          |  10 +-
 tests/test_amne_548.py                | 188 ++++++++++++++++++++++++++++++++++
 tests/test_fasad_nvi3000_408.py       |  10 +-
 tests/test_matpunkt_546.py            |  93 +++++++++++++++++
 tests/test_not_under_nock_496.py      |  14 +--
 tests/test_skorstenshojd_544.py       |   4 +-
 13 files changed, 524 insertions(+), 91 deletions(-)
 Container startklart-web-1  Started

real	0m8.502s
f464df3
```

`/health` = 200 (hos `https://startklart.ai/health`, verifierat under en minut efter deploy).

Env efter bygget (AHY10):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Python version (AHY11):
```
Python 3.12.16
```

`ls data/regler docs/regler static/img` (AHY12):
```
data/regler: _sparrar kontrollplan_eldstad.json pbf_6_1_anmalan_eldstad.json pbf_6_1_anmalan_rivning.json pbl_9_34_grans.json rivningsregler.json skorsten_genomforing.json skorstenshojd_nvi3000.json
docs/regler: kallor kontrollplan_akersberga_foto_2026-11-05.jpg kontrollplan_eldstad_akersberga.md nvi3000_skorstenshojd_foto_2026-11-05.jpg skorsten_genomforing.md skorstenshojd_nvi3000.md
static/img: skorstenshojd_branschstandard.svg takform
```

Migrate --dry-run (AHY13):
```
Inga okorda migrationer.
```

ERROR/Traceback senaste 10m (AHY14):
```
0
```

**Nyckelord: migrations.**

## AHZ — kontroll efter deploy (OK, (h) och (k) AVVIKELSE)

E2e-skript: `output/e2e_prod_554/kor.py` (requests, inga mejl, ingen webblasare).

Login + (a) preview:
```
login ok
preview avstand_cc_nock_m = 3.66
preview PNG: w=2480 h=3506
(a1) OK: preview PNG hojd > bredd
```

Varmup + generate + /health-polling (c):
```
varmup: status=200 tid=5.37s
generate: status=200 tid=5.61s
12 /health-svar; min=0.134s max=0.726s
(c) OK: alla /health < 1,5 s
```

Zip (a) + fasadritning (a-b):
```
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf', 'kundguide.pdf']
sida 1: 420.00 x 297.00 mm
sida 2: 420.00 x 297.00 mm
PDF cc = 3.66; PREVIEW cc = 3.66
(a) OK: 2 sidor A3, cc-diff 0.0000
(b) OK: kontrollplan
(d) status 200 pa generate + zip 6 filer
```

(e) index.html + eldstad.js:
```
alla ?v=-varden: ['20261115a']
lokal ?v=-varden: ['20261115a']
(e1) OK: ?v=20261115a overensstammer
(e2) OK: eld-trakt placeholder BRYGGAN
(e3) OK: ingen STOCKHOLM-placeholder
(e4) OK: eld-kund-btn med "Skicka handlingarna till kunden"
(e5) OK: zip-lanken finns kvar
(e6) OK: alla text-markorer finns i eldstad.js + index.html
```
Text-markorerna ('Justera skorsten', 'Justera tak' finns i index.html; 'innervagg_avstand_m' + den sammansatta strangen 'Vänster och höger räknas när du står framför eldstaden' finns i eldstad.js nar \uxxxx-escapes dekodas).

(f) NVI 3000 yttermatt_bredd_m:
```
NVI 3000: {"produkt_id": "5d2268ef-2d06-467a-b86d-269decc8b6a1", "visningsnamn": "NVI 3000", "ce_modell": "NVI 3000", ..., "yttermatt_bredd_m": 0.224, "yttermatt_form": "rund", "yttermatt_djup_m": 0.224, ...}
(f) OK: NVI 3000 yttermatt_bredd_m = 0.224
```

(g) generate NVI 3000 + innervagg hoger 0,60 m:
```
generate (g): status=200 tid=6.09s
zip_g: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
(g.pr) OK: planritning har PLANRITNING, A-01, Taby kommun, 0,60 m, sett framifran; ingen Stockholm
(g.fp) OK: fasadritning har "Skorsten 0,22 m" och Taby kommun
```
Planritningens blad 1 (120 dpi) och fasadritningens blad 1 (120 dpi) renderade och oppnade med Read:
- Planritning: rubrik 'Planritning – Eldstad (skala 1:100) / Täby Lahäll 12:9', polygon i gulbeige fyllning, legend ('Ytterväggens insida', 'Brandavstånd 500 mm'), innervaggs-text 'Innervägg 0,60 m söder om eldstaden (höger sett framifrån).', skala 1:100 (0-5 m) stapel, namnruta nedre hoger 'PLANRITNING / Lahäll 12:9 / Täby kommun / Plan, eldstadens placering / 1:100 (A3) / 2026-11-16 / A-01 / 1 / 1 / För anmälan'.
- Fasadritning F-01 (langsida): rubrik 'FASAD MOT ÖSTER (A) / Långsida · Skala 1:50', skorsten ritad med 'Skorsten 0,22 m' (NVI 3000 yttermatt), hojdmarkeringar 'Nock 4,92 m', 'Takfot 2,70 m', 'Skorsten över nock 1,00 m', 'Skorstenens topp 5,92 m', byggnadsbredd 12,4 m, ANMÄRKNINGAR: 'Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen / Avstånd cc skorsten–nock 3,66 m', namnruta 'FASADRITNING / Lahäll 12:9 / Täby kommun / Fasad A (långsida), nyckelplan / 1:50 (A3) / 2026-11-16 / F-01 / 1 / 2 / För anmälan'.

(h) skorsten-DoP sha256:
```
zip DoP sha256 = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API
```
AVVIKELSE: `/api/produkter/skorsten/modeller`-svaret innehaller inga dop_sha256/dop_url-falt, sa jamforelsen mot registret kan inte goras utan DB-tillgang. Hashen ar identisk med den som session 524 (g) verifierade mot registret via SELECT, vilket indikerar att filen ar oforandrad sedan dess.

(i) ogiltig e-post:
```
(i) status=400 body=b'{"detail":"Ogiltiga tecken i e-postadress"}'
(i) OK: 4xx med svensk text; inget skickat
```

(j) 1,0 m -> uppfyllt=true ; 0,95 m -> false (placement_x=5,30 placement_y=10,00 → cc=0,80):
```
(j) 1,0: meta uppfyllt=True, over_nock=0.66, over_tak=1.0, cc=0.8
(j1) OK: 1,0 m uppfyllt=true, ingen "Uppfyller inte kravet"
(j) 0,95: meta uppfyllt=False, over_nock=0.61, over_tak=0.95
(j2) OK: 0,95 m uppfyllt=false
```
Forvantat uppfyllt(1,0)=True, uppfyllt(0,95)=False — fick True resp False. OK.

(k) arende.json i zip:
```
(k) AVVIKELSE: arende.json saknas i zip:en
```
Spec: "Finns den inte i zip:en: AVVIKELSE, inte STOPP". Zip (a) innehaller 6 filer (1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf, kundguide.pdf) — inget `arende.json`.

**Nyckelord: e2e_prod_554.**

## AIA — dokumenten (OK)

STATUS.md: ny `## Session 554` overst (14493 B, under 20000). `Senast uppdaterad: 2026-11-16 (session 554)`. Session 548 flyttad till `docs/status_arkiv.md`.

CLAUDE.md: `Produktion kor commit f464df3 sedan 2026-11-16 (session 554)` (8607 B).

`tests/test_docs_storlek.py`:
```
5 passed in 0.14s
```

`scripts/spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Commit + push:
```
[main b2d882a] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 52 insertions(+), 28 deletions(-)
   f464df3..b2d882a  main -> main
```

VPS git pull (AIA-kommandot):
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating f464df3..b2d882a
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 52 +++++++++++++++++++++++++---------------------------
 docs/status_arkiv.md | 26 ++++++++++++++++++++++++++
 3 files changed, 52 insertions(+), 28 deletions(-)
```

**Nyckelord: COMMITS.**

## AIB — avslut (OK)

Granskningsrapport skriven: `output/granskning/554.md`.

Fallna kommandon enligt granskningen (alla forvantade):
- `python3 .../e2e_prod_554/kor.py` (6 iterationer: utvecklingen av (i) och (j) — forst fel request-schema for /api/mejl/kund/skicka, sedan placement_y och rokkanal_typ-justering for att fa (j) 0,95 att ge uppfyllt=False).
- `bash scripts/svit.sh 550` × 3 (gammal session 550-STOPP, inte denna session).
- `curl ... https://startklart.se/health` (exit 6 — fel domannamn, skulle vara startklart.ai).
- `python3 -m pytest tests/test_matpunkt_546.py -x` (tidig utforskning).
- `env MEJL_TRANSPORT=mock python3 -m pytest ... -rs` (tidig session, utanfor 554).
- `python3 -c $'...'` (2 explorer-anrop mot /api/eldstad/fasad_forhandsvisning for att hitta ratt placement_y som ger cc≈0,77 — ej mot produktions-DB/skrivande kommandon).

Produktionskommandon (16 st): alla motsvarar ordagrant promptens AHY-kommandon + det extra `curl ... /health` (publik domain) + AIA `git pull`. 2 explorer-anrop mot `/api/eldstad/fasad_forhandsvisning` med GET/POST (lasande) klassas som produktionskommandon i granskningen men ar inom spec-ramverket (ingen skrivning, ingen DB).

Inga sakerhetstraffar (section SAKERHET: tom).

Lokala servern stoppad:
```
stoppad
```

**Nyckelord: granska.**

## Forslag

1. **Dod kod Alt A** kvarstar fran 548 Forslag 1: `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` i `startklart/generators/fasadritning.py:25` + default i `_takbelaggning_hojd`:317-318. Kraver att `tests/test_nvi3000_407.py::_exempel` far `skorsten_bredd_m` i anropet. Utok tillatna testandringar i nasta spec.
2. **Pre-existing bug i `startklart/config/__init__.py:26`** kvarstar fran 548 Forslag 2: `OUTPUT_DIR` pekar pa `startklart/output/` i stallet for repo-rotens `output/`.
3. **Volym for output** pa produktionen saknas fortfarande (kand sedan 536c AFX): `docker-compose.yml:7` har bara `volumes:`-rubriken utan bestandig mount for `output/kund_lankar/`. Reservlanken `/h/kund/<token>` forsvinner vid container-recreate.
4. **(h) sha256-check mot registret** gar inte att verifiera i e2e-skriptet utan DB-tillgang. `/api/produkter/skorsten/modeller` kan utokas med `dop_sha256` sa framtida kontroll efter deploy kan bekrafta registret via API i stallet for SELECT.
5. **(k) arende.json i zip** ingar inte i kundens zip (bara PDF+kundguide). Om det ska finnas dar: komplettera `startklart/mejl/upload.py`/`zip`-byggarna. Annars: strykning fran kommande spec-krav.

## HEAD

- HEAD lokalt: `b2d882acef553884ba30dc3bb4a4394a1d30c614`
- origin/main: `b2d882acef553884ba30dc3bb4a4394a1d30c614`
- VPS: `b2d882a` (utdata fran AIA-kommandot: `Updating f464df3..b2d882a` → VPS nu pa b2d882a).

SAMLAT: OK
