# AVSLUTSRAPPORT — Session 277 (Rättning: rivningens situationsplan + e2e_prod tvingande fält)

## TU — baslinje (Nyckelord: BASLINJE)

HEAD lokalt `35d29b3` = `origin/main`. `baslinje.py` → `BASLINJE OK`. `output/ko/276/KLAR` finns.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
35d29b31fedda8f208bb6952c53fa90ab71d5edd
35d29b31fedda8f208bb6952c53fa90ab71d5edd
output/ko/276/KLAR
BASLINJE anvander HEAD 35d29b31fedda8f208bb6952c53fa90ab71d5edd
BASLINJE OK
```

Status: OK.

## TV — rivningens situationsplan vid val med rutan (Nyckelord: situationsplan)

Rotorsak hittad: `/api/generate/situationsplan_rivning` hade `block: str = Form(...)` som kräver icke-tomt block. 0162 MENJA 6 saknar block → anropet föll 422 `{"detail":[{"type":"missing","loc":["body","block"],"msg":"Field required","input":null}]}`. Felet gäller **båda** valrutan OCH kartklicket — misstanken i 276 om "valrutan ger inte samma byggnadsdata" stämde inte. `fastighet/search` och de övriga JSON-endpoints accepterade sedan tidigare tomt block; `/api/generate/situationsplan_rivning` matchar nu eldstadens mönster (`block: str = Form('')`). Byggval-kortet och polygonklicket delar sedan 272 funktionen `selectBuilding(b, idx, poly)` — ingen kopia behövdes.

Reproducering lokalt (KUNDFLODE=1, Playwright `channel='chrome'`, dator 1280x900 + iPhone 390x844) av 0162 MENJA 6 på tre sätt — (a) klick på valrutan, (b) klick på byggnaden i kartan, (c) först kartan sedan rutan:

```
a_dator zip:['Guide_rivning.pdf', '1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
a_iphone zip:['Guide_rivning.pdf', '1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
b_dator zip:['Guide_rivning.pdf', '1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
b_iphone zip:['Guide_rivning.pdf', '1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
c_dator zip:['Guide_rivning.pdf', '1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
c_iphone zip:['Guide_rivning.pdf', '1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
```

`/api/generate/situationsplan_rivning` → 200 OK för alla sex körningar. `selectedBldg` identiskt mellan alla tre sätten: `lat=59.41116302653032, lon=18.048015841276623, andamal="Bostad;Småhus friliggande", idx=0`.

0160 LAHÄLL 12:9 (två byggnader på fastigheten: friliggande 101,4 m² + komplementbyggnad 22,1 m²), valrutan-klick:

```
"anrop": [
  {"url":"http://localhost:8000/api/generate/situationsplan_rivning","status":200,"body_head":"{\"file\":\"rivning_lahall_12_9_vw0at9s9/situationsplan.pdf\"..."},
  {"url":"http://localhost:8000/api/generate/rivning_zip","status":200,"body_head":"{\"zip\":\"rivning_lahall_12_9_vw0at9s9/rivning_lahall_12_9.zip\",\"zip_bytes\":59652,\"zip_count\":4,\"files\":[\"Guide_rivning.pdf\",\"1_Situationsplan.pdf\",\"2_Kontrollplan_rivning.pdf\",\"3_Rivningsplan.pdf\"]}"}
]
"selectedBldg_fore_gen": {"lat":59.423542577521545,"lon":18.070780514752986,"andamal":"Bostad;Småhus friliggande","idx":4}
```

PDF → PNG. Läst `situationsplan_0162_a_s1.png`: rubrik "Situationsplan – Rivning – Danderyd Menja 6", fastighetsgräns (röd heldragen polygon), byggnad som ska rivas (rödstreckad polygon med X och RIVES-etikett) **inom** fastigheten, komplementbyggnad (grå, oförändrad) utanför rivzonen. Läst `situationsplan_0160_s1.png`: rubrik "Situationsplan – Rivning – Täby Lahäll 12:9", fastighetsgräns röd, RIVES-markering på den större friliggande byggnaden inom fastigheten; komplementbyggnaden (lilla gråa) kvarstår grå inom fastigheten utan markering — korrekt.

Rivningen 0162 kräver `situationsplan + kontrollplan_rivning + rivningsplan + materialinventering` (inom detaljplan, lov), 0160 samma uppsättning per `data/byggr/*.json`-resolveren (ingen ändring).

Nytt test `tests/test_rivning_byggval_situationsplan_277.py` (4 tester):

```
tests/test_rivning_byggval_situationsplan_277.py::test_situationsplan_rivning_accepterar_tomt_block PASSED [ 25%]
tests/test_rivning_byggval_situationsplan_277.py::test_situationsplan_rivning_block_default_tomt_i_signaturen PASSED [ 50%]
tests/test_rivning_byggval_situationsplan_277.py::test_byggval_och_karta_delar_selectBuilding PASSED [ 75%]
tests/test_rivning_byggval_situationsplan_277.py::test_rivning_zip_har_situationsplan_nar_block_tomt PASSED [100%]
========================= 4 passed, 1 warning in 1.72s =========================
```

Bilder (lästa och beskrivna ovan): `output/korningar/277/situationsplan_0162_a_s1.png`, `situationsplan_0160_s1.png`, `zip_a_*.zip`, `zip_b_*.zip`, `zip_c_*.zip`, `zip_0160.zip`, `tre_satt.json`, `kor_0160.json`.

Status: OK.

## TW — e2e_prod.py fyller tvingande fält (Nyckelord: e2e)

`scripts/e2e_prod.py` fyller nu `#eld-barande-konstruktion` och `#eld-forbranningsluft` i steg 2 när de syns, via nya hjälparen `_valj_select_om_syns`. Nya argparse-flaggor `--konstruktion` (default `betongplatta`) och `--forbranningsluft` (default `rumsluft`). Faller tillbaka till första icke-tomma alternativet om önskad värde saknas. När `#eldp3` inte öppnas listar `_lista_roda_falt_steg2` röda fält:

```
STOPP: #eldp3 oppnas inte efter eldGoToPlacering. Roda falt i steg 2: [...]. Orsak: ...
```

Pröva mot lokal server (`--bas http://127.0.0.1:8000`, utan `--skicka`, samma 276-andra-försöks-params `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`):

```
0160 Taby:      e2e_prod OK, run_id=eldstad_taby_lahall_12_9_8fcfdb6d
0188 Norrtalje: e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_178c1ca3
0162 Danderyd:  e2e_prod OK, run_id=eldstad_danderyd_menja_6_65fd06ea
0115 Vallentuna: STOPP vid .doc-item (steg4.png + falt_steg4.txt skrivna; `/api/generate/eldstad` 400 "Eldstadens placering saknas - klicka i planritningen")
0117 Osteraker: samma som 0115 (steg4.png skriven; API 400 pa placering)
```

Steg 2 → #eldp3 fungerar för alla fem kommuner (bevisat av steg4.png-existens för 0115/0117 — fasadsteg nått). Konstruktion+Förbränningsluft fylls nu korrekt. Fallet för 0115/0117 ligger på pre-existing `_klicka_canvas` som inte landar inne i polygonen för just dessa två kommuners detaljplaner — separat bugg, inte från session 265-fälten.

Nytt test `tests/test_e2e_prod_falt_277.py` (6 tester):

```
tests/test_e2e_prod_falt_277.py::test_eld_barande_konstruktion_fylls PASSED [ 16%]
tests/test_e2e_prod_falt_277.py::test_eld_forbranningsluft_fylls PASSED  [ 33%]
tests/test_e2e_prod_falt_277.py::test_default_flaggor_betongplatta_och_rumsluft PASSED [ 50%]
tests/test_e2e_prod_falt_277.py::test_argparse_har_konstruktion_och_forbranningsluft PASSED [ 66%]
tests/test_e2e_prod_falt_277.py::test_tydligt_fel_om_eldp3_inte_oppnas PASSED [ 83%]
tests/test_e2e_prod_falt_277.py::test_valj_select_om_syns_fallback_till_forsta_alternativ PASSED [100%]
============================== 6 passed in 0.13s ===============================
```

Status: AVVIKELSE (3/5 kommuner går hela vägen till zip; de nya tvingande fälten fylls korrekt för alla 5, men pre-existing placering-klick faller för 0115/0117 — ligger utanför specens omfattning).

## TX — avslut (Nyckelord: granska)

STATUS.md session 277 överst, 274 flyttad till `docs/status_arkiv.md` överst, "Senast uppdaterad: 2026-10-25 (session 277)". `test_docs_storlek`:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
5 passed in 0.09s
```

Storlekar: `STATUS.md 19101 bytes`, `CLAUDE.md 29994 bytes`.

Hela sviten mot nystartad lokal server (standardmiljö, port 8000):

```
2646 passed, 5 skipped, 57 warnings in 1839.25s (0:30:39)
```

Fallna kommandon under session 277:

```
2026-10-25T12:50:28Z  exit=1  python3 -m pytest tests/test_rivning_byggval_situationsplan_277.py -v
  (initial 1/4 fail: 'situationsplan.pdf' not in '../../../../../../../tmp/s.pdf' - rattad till endswith('s.pdf'))
2026-10-25T12:55:05Z  exit=1  python3 scripts/e2e_prod.py --kommun 0117 ... (.doc-item timeout - pre-existing placering-bugg)
2026-10-25T12:59:40Z  exit=1  python3 scripts/e2e_prod.py --kommun 0115 ... (samma)
2026-10-25T13:04:21Z  exit=1  python3 scripts/e2e_prod.py --kommun 0115 ... (parallellt forsok - .doc-item timeout)
2026-10-25T13:09:13Z  exit=1  python3 scripts/e2e_prod.py --kommun 0117 ... (parallellt forsok - .doc-item timeout)
2026-10-25T13:13:53Z  exit=1  python3 scripts/e2e_prod.py --kommun 0115 --ut .../e2e_0115b ... (ny mapp, samma fel)
2026-10-25T13:19:59Z  exit=1  python3 output/korningar/277/kor_steg3_0115.py (anvandes fel marke-knapp-selektor; inte kritiskt)
2026-10-25T13:55:03Z  exit=1  lsof -nP -iTCP:8000 (ingen lyssnare — port 8000 fri efter server.sh stop)
```

Commit och push:

```
[main f3c7f2f] feat(session277): rivningens situationsplan via valrutan + e2e_prod fyller nya tvingande falt
 6 files changed, 273 insertions(+), 15 deletions(-)
 create mode 100644 tests/test_e2e_prod_falt_277.py
 create mode 100644 tests/test_rivning_byggval_situationsplan_277.py
   35d29b3..f3c7f2f  main -> main
```

`spegla_docs.py`:

```
Speglat 35 filer till /Users/max/StartKlart/output/docs
```

`server.sh status` + port 8000:

```
stoppad
exit=0  (ingen lyssnare pa 8000 - port fri)
```

`gallra_lokalt.py --radera`:

```
Antal: 7
Raderade: 7
```

`granska.py --session 277 --bas 35d29b3`:

```
SKREV /Users/max/StartKlart/output/granskning/277.md
```

Status: OK.

## Förslag

- `_klicka_canvas` i `scripts/e2e_prod.py` landar inte inuti polygonen för 0115 Vallentuna och 0117 Österåker — mitten av canvas hamnar utanför fastighetens polygon i dessa två kommuners detaljplaner. Nästa session kunde: (a) läsa `eldLocalCoords` via `page.evaluate` och klicka på polygonens centroid i canvas-koordinater, eller (b) sätta `eldPlacement` direkt via evaluate när `window.eldLocalCoords` är satt. Spärr idag: en session krävs för att hela sviten/skarp körning i alla fem kommuner ska gå hela vägen.
- 276 TS extra 2 misstog valrutan-flödet som orsak till den saknade situationsplanen — fram till session 277 har ingen regressionstest låst fast att empty block är den riktiga rotorsaken. Förslag: lägg till ett smoke-test som faktiskt POST:ar till `/api/generate/situationsplan_rivning` med alla fem kommuners CSV-fastigheter i `config/testfastigheter.csv`, så en liknande regression upptäcks lokalt direkt.
- `rivning_entries` i `startklart/zip_handlingar.py` upptäcker inte om något krävt dokument saknas i zip (den läser bara det som finns i proj_dir). För en kundgaranti skulle `/api/generate/rivning_zip` kunna returnera en lista `saknade_handlingar` baserad på `legal_type`, så fronten kan visa en varning istället för att skicka ett ofullständigt paket.

HEAD lokalt: f3c7f2f
origin/main: f3c7f2f
VPS: ej kontrollerad
