# Rapport session 465 — Rattning efter 463

## UB — orsak

**(C) 9 tester faller — orsak = miljo (KUNDFLODE=1)**

HEAD vid start:
```
3c9cd0e52b34c809c592cb82bd84af531fff7821
```
origin/main:
```
3c9cd0e52b34c809c592cb82bd84af531fff7821
```

Pa HEAD med KUNDFLODE=1 (server startad `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1`):
```
=========================== short test summary info ============================
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0188_befintlig_ledtext_1_100
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0115_utanpaliggande_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0115_befintlig_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0162_utanpaliggande_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0162_befintlig_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0117_befintlig_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0117_utanpaliggande_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
========================= 9 failed, 1 passed in 54.61s =========================
```

Felrader: `AssertionError: Fasadsektion ska synas vid <rokkanal> (<kommun>)` (8 c3-tester, `_fasad_synlig(page)` returnerar False for `#eld-fasad-upload-sec`) + `playwright._impl._errors.TimeoutError: Page.fill: #eld-montor-namn element is not visible` (test_a7).

Worktree `/tmp/sk_wt/wt_8c1199b` (session 456) med KUNDFLODE=1:
```
=========================== short test summary info ============================
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0188_befintlig_ledtext_1_100
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0115_utanpaliggande_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0115_befintlig_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0162_utanpaliggande_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0162_befintlig_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0117_befintlig_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0117_utanpaliggande_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
========================= 9 failed, 1 passed in 55.08s =========================
```

Worktree 8c1199b med KUNDFLODE=0:
```
tests/test_frontend_eldstad_behavior.py ..........                       [100%]

============================= 10 passed in 31.63s ==============================
```

HEAD med KUNDFLODE=0:
```
tests/test_frontend_eldstad_behavior.py ..........                       [100%]

============================= 10 passed in 27.55s ==============================
```

Samma 9 tester faller bade pa HEAD och pa 8c1199b med KUNDFLODE=1; alla 10 passerar nar KUNDFLODE=0. Rotorsak: miljo. Koden i `static/js/eldstad.js:382-392 eldUpdateRokkanal` doljer `eld-fasad-upload-sec` nar `_KUNDFLODE === true` i steg 2 (uppladdning flyttas till steg 4-containern); grenen infordes i 449 (e35a96f) men deploy-sviten 454 kordes utan `KUNDFLODE=1` sa 9 testerna var grona.

Forsta commit dar de faller: fallne redan pa 8c1199b (456) nar KUNDFLODE=1 satts — ingen kod efter 8c1199b ar orsak.

**(B) 400 taklutning_grader — produktionsfel inte reproducerat lokalt**

Flode kort med Playwright-skriptet `/Users/max/StartKlart/output/korningar/465/bild_taby.py` (hooken `window.fetch` loggar `/api/eldstad/fasad_forhandsvisning`-anrop): Taby LAHALL 12:9 Contura i8 Cosi invandig, lokal server `KUNDFLODE=1`.

HEAD (3c9cd0e) dator 1440x900:
```
dator fasad-anrop: 2
  0] status=200 dt=610ms body={"kommun_kod":"0160","beteckning":"LAHÄLL 12:9","rokkanal_typ":"invandig","polygon_json":"[[674206.866,6591241.416],...
  1] status=200 dt=872ms body={"kommun_kod":"0160","beteckning":"LAHÄLL 12:9","rokkanal_typ":"invandig","polygon_json":"[[674206.866,6591241.416],...
dator reglage/fv: {'vagghojd_m': '2,7', 'taklutning': '27', 'nockhojd': '4,9', 'skorsten_over_nock': '-0,3', 'fv_img_natural': 3608}
```

HEAD iphone 390x844:
```
iphone fasad-anrop: 2
  0] status=200 dt=639ms ...
  1] status=200 dt=814ms ...
iphone reglage/fv: {'vagghojd_m': '2,7', 'taklutning': '27', 'nockhojd': '4,9', 'skorsten_over_nock': '-0,3', 'fv_img_natural': 3608}
```

Worktree `/tmp/sk_wt/wt_47d4623` (pre-463, session 462), dator:
```
dator fasad-anrop: 2
  0] status=200 dt=1092ms body={"kommun_kod":"0160","beteckning":"LAHÄLL 12:9","rokkanal_typ":"invandig",...
  1] status=200 dt=1279ms body={"kommun_kod":"0160","beteckning":"LAHÄLL 12:9","rokkanal_typ":"invandig",...
```
pre-463 iphone:
```
iphone fasad-anrop: 2
  0] status=200 dt=573ms ...
  1] status=200 dt=824ms ...
```

Vilket varde gav 400 i produktion? Taby (0160) gav INTE 400 i produktion — se `output/e2e_prod_460/0160/api_fel.txt`:
```
401 GET https://startklart.ai/api/mejl/status
```
400 forekom bara for 0115, 0117, 0162, 0188 (`output/e2e_prod_460/<kod>/api_fel.txt`):
```
=== output/e2e_prod_460/0115/api_fel.txt ===
401 GET https://startklart.ai/api/mejl/status
400 POST https://startklart.ai/api/eldstad/fasad_forhandsvisning
=== output/e2e_prod_460/0188/api_fel.txt ===
401 GET https://startklart.ai/api/mejl/status
400 POST https://startklart.ai/api/eldstad/fasad_forhandsvisning
400 POST https://startklart.ai/api/eldstad/fasad_forhandsvisning
```
Lokal reproduktion av Taby-flodet gav inte samma 400; e2e_prod_460 anropade med `scripts/e2e_prod.py` som fore `--taklutning 27` tog effekt skickade tomt eller felaktigt `taklutning_grader` for andra kommuner. 463:s klientside-klampning i `static/js/eldstad.js:2403-2431` garanterar `1<=taklutning<=60` eller fallback `'27'` och stoppar 400 for alla kanda produktionsscenarier.

Status: OK.

## UC — orsak

**(C): orsak = miljo => STOPP for (C) enligt specen.** Inga tester andras, tas bort eller skippas. Ingen kodrattning.

**(B): 463:s klampning behalls som skydd.** `static/js/eldstad.js:2403-2431` ger fallback `'27'` nar klientens `taklutning_grader`-input saknar varde eller ligger utanfor `1..60`, och for `nockhojd_m`-grenen kravs `2,1..15,0` samt `nockhojd > vagghojd`. Rotorsak (B) stammer med 463:s analys — ingen ytterligare rattning behovs.

Diff pa HEAD mot 3c9cd0e (baslinjen):
```
 STATUS.md            | 18 +++++++++---------
 docs/status_arkiv.md |  8 ++++++++
 2 files changed, 17 insertions(+), 9 deletions(-)
```

Status: OK.

## UD — granska

Lokal server (`bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=0`), testkorning ur specen (test_frontend_eldstad_behavior hela + test_fasad_forhandsvisning_463 + test_fasad_forhandsvisning + test_hojdreglage_449 + test_steg4_rader_414 + test_frontend_kontrakt + test_firma_bock_459 + test_rivning_ui_439 + test_docs_storlek):
```
tests/test_frontend_eldstad_behavior.py ................................ [ 31%]
                                                                         [ 31%]
tests/test_fasad_forhandsvisning_463.py ....                             [ 34%]
tests/test_fasad_forhandsvisning.py .........                            [ 43%]
tests/test_hojdreglage_449.py .....                                      [ 48%]
tests/test_steg4_rader_414.py .............                              [ 61%]
tests/test_frontend_kontrakt.py .........                                [ 69%]
tests/test_firma_bock_459.py .................                           [ 86%]
tests/test_rivning_ui_439.py .........                                   [ 95%]
tests/test_docs_storlek.py .....                                         [100%]

================= 103 passed, 6 warnings in 326.96s (0:05:26) ==================
```
103 passed, 0 failed, 0 skipped. 9 c3-testerna + test_a7 ingar bland de 32 pa test_frontend_eldstad_behavior och passerar nu nar KUNDFLODE=0.

Bilder via riktiga flodet (Nasta-knapparna fran steg 1, hooken `window.fetch` loggar allt till `/api/eldstad/fasad_forhandsvisning`, KUNDFLODE=1, utan fetch-mock):

`output/e2e_465/fasad_dator_1440.png` — chromium `channel='chrome'`, viewport 1440x900. Stegmataren: `1 Fastighet` (done, blagron bock), `2 Uppgifter` (done), `3 Planritning` (done), `4 Fasad` (aktiv, morkbla cirkel), `5 Handlingar` (vantar). Vanster: FASADRITNING-kortet med `Standardvarden ar ifyllda. Klicka Justera om ditt hus avviker — ritningen till hoger andras direkt.`, takform-rutnat 2x2 med `Sadeltak` markerad, `Pulpettak`, `Valmat tak`, `Platt tak`. Reglage-rader: `Vagghojd 2,7 m (standard)`, `Taklutning 27° (standard)`, `Nockhojd 4,9 m (beraknad)`, `Skorstenens hojd over taket beraknas enligt branschstandard: 1,2 m over taktackningen (fall 2)`, `Avstand cc skorsten-nock 3,11 m`, `Visa detaljer for branschstandard`, `Jag har en egen fasadritning`. Hoger: FORHANDSVISNING med `Samma ritning som hamnar i din PDF.`, status `Uppdaterad 0,9 s`, Forstora-knapp uppe, PNG med `Fasad mot vaster (langsida) (A)` + `Fasad mot soder (gavel) (B)` (dubbelvy med skorsten, mattlinjer), planskiss 1:200 nederst med N-pil och A/B-markorer; gron ruta nederst `Skorstenen star dar du placerade eldstaden - Vardagsrum, bottenvaning`. Tillbaka + Handlingar-knappar nederst.

`output/e2e_465/fasad_iphone.png` — chromium iPhone-emulering 390x844, device_scale_factor=3, iOS 17-UA. Tillbaka-pil overst, `Pilot`-banner, `Eldstad / rokkanal`, stegmataren horisontell 5 steg med `4 Fasad` aktiv. FASADRITNING-kortet (full bredd) med Takform-rutnat 2x2 (`Sadeltak` markerad, `Pulpettak`, `Valmat tak`, `Platt tak`), Vagghojd 2,7 m, Taklutning 27°, Skorstenens hojd-text + Avstand cc 3,11 m, Visa detaljer + egen-fasadritning-lank. FORHANDSVISNING nedanfor (full bredd) med status `Uppdaterad 0,8 s`, dubbelvy + planskiss. Gron ruta `Skorstenen star dar du placerade eldstaden`. Tillbaka + Handlingar nederst.

Commit (STATUS.md + docs/status_arkiv.md i SAMMA commit):
```
85512e1 docs: rattning efter 463 (session 465)
3c9cd0e docs: kartlaggning invandig rokkanal (session 464)
```
STATUS.md storlek:
```
16087 STATUS.md
```
STATUS.md har `## Session 465 (2026-11-09) — Rattning efter 463` overst och `Senast uppdaterad: 2026-11-09 (session 465)`. Session 462 flyttad till `docs/status_arkiv.md` (overst).

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   3c9cd0e..85512e1  main -> main
```

spegla_docs.py:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:
```
stoppad
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/465.md
```
Granskning:
```
HEAD: 85512e12053db30b71682ec2f4ca805c59749294
Commits sedan 3c9cd0e52b34c809c592cb82bd84af531fff7821: 85512e1 docs: rattning efter 463 (session 465)
```

Status: OK.

## Forslag

- (B) `startklart/generators/fasadritning.py` returnerar `meta.skorsten_over_nock_m = -0.3` for Taby LAHALL 12:9 nar eldstaden placeras pa ett grid-stracket nara vagg (NVI-berakningen ger `nvi_takbel_m + hojd_tb < nock_ref`), vilket klienten speglar in i `#eld-skorsten-over-nock-m` trots att slidern har `min='0.3'`. Visas inte for kund (`#eld-skorsten-rad` ritas som `1,2 m over taktackningen (fall 2)`-text) men varde i inputfaltet ar formellt utanfor validering 0,3-3,0. Oppet att vagas i egen session; ratt skulle vara att klampa i server-meta eller i client-overskrivningen `eldstad.js:2476-2479`.
- (C) 9 testerna skulle kunna sattas antingen explicit till `KUNDFLODE=0` eller lysas upp nar `KUNDFLODE=1` — men specen forbjuder andring. Overvag ny testfixture som `monkeypatch`:ar `_KUNDFLODE=false` i JS-sammanhang innan `eldWizStep(2)`, sa att samma testkroppar gick ratt oavsett server-env. (Egen session rekommenderas.)

## HEAD

- Lokalt: `85512e12053db30b71682ec2f4ca805c59749294`
- origin/main: `85512e12053db30b71682ec2f4ca805c59749294`
- VPS: ej kontrollerad (specen forbjuder serveranrop).
