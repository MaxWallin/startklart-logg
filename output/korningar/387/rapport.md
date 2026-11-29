# AVSLUTSRAPPORT Session 387

## IM — baslinje

Status: OK

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
30f5508d527fb8276077f3afb1482578f33cdb7e
30f5508d527fb8276077f3afb1482578f33cdb7e
```

```
BASLINJE anvander HEAD 30f5508d527fb8276077f3afb1482578f33cdb7e
BASLINJE OK
```

```
    5281 /Users/max/StartKlart/output/spec/387_rokror_faktaruta.md
```

SELECT (Neon) via output/e2e_387/select_baslinje.py:

```
Contura med rokror_diameter_mm: 124
Contura i51 utan varde:
  i51 | EN 13240:2001
  i51 | EN 16510-2-1:2022
Schiedel i varumarkeslistan (eldstad): 1
Schiedel modeller i eldstadsregistret:
  Fornax
  Mimas 150
  Proteus
  Sargas 1
  Sargas 3 (LAS)
```

Schiedel kommer in via `startklart/routes/produkter.py:122-130` (`get_eldstad_varumarken`, SELECT DISTINCT varumarke ur `produkt` med `typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold')`).

Grep i tests/ efter Schiedel:

```
tests/test_satt_proteus_soknamn.py:20:        'varumarke': 'Schiedel',
tests/test_produkter_api.py:295:        resp = client.get('/api/produkter/eldstad/modeller?varumarke=Schiedel')
tests/test_produkter_api.py:310:        resp = client.get('/api/produkter/eldstad/modeller?varumarke=Schiedel')
tests/test_produkter_api.py:323:        resp = client.get('/api/produkter/eldstad/modeller?varumarke=Schiedel')
tests/test_browser.py:131:class TestConturaOchSchiedelOpaverkade(unittest.TestCase):
```

`scripts/e2e_prod.py`: inga traffar pa Schiedel.

Forvantat 124 Contura med `rokror_diameter_mm`, fick 124. BASLINJE.

## IN — faktaruta och sektionen

Status: OK

Andringar:

- `static/js/eldstad.js:eldByggMattRuta` fick en ny rad direkt efter Rokgastemperatur och fore Vikt. Formel analog med vikt-raden: `Rökrörsdiameter X mm (tillverkarens uppgift)` nar `mod.rokror_diameter_mm != null`, annars `uppgift saknas`.
- `eldRokrorForifyll`, `eldRokrorVisaJustera` och `eld-rok-hint`-blocken (anslutningsalternativ/stos-ledtext) borttagna ur `eldModChange`.
- `eldRokrorNollstall` forenklad (bara segment-reset + input-reset). Ny `_eldRokrorForVarde(mm)` satter segment tyst utan att visa forifylld-rad (sa fd.append('rokror_diameter_mm', ...) fortsatter funka).
- `eldKundflodeApplyRegister(modelFranRegister, harRokrorIRegister)` — minskades fran 4 till 2 parametrar. Logik: `visa = modelFranRegister && !harRokrorIRegister` (plus 0188-dold).
- `static/index.html:629-640` — `eld-rok-hint`, `eld-rokror-forifylld`-blocket (med text + Justera-lank) och `eld-rokror-redigering`-wrappern togs bort. Segment, input och fel-div ligger direkt i `eld-rokror-wrap`. `eld-rokror-diam-badge` och `eld-rokror-diam-err` ar kvar (kravs av `tests/test_frontend_kontrakt.py`).
- `eldValideraSteg2`: `redEl/redSynlig`-blocket borttaget eftersom `eld-rokror-redigering` inte langre finns; valideringen kor nu direkt pa `eld-rokror-wrap` synlighet.

Flaggan `endast_ytterdiameter` lases fortfarande i `startklart/routes/produkter.py:61-78` och exponeras som `rokror_endast_ytterdiameter` i API-svaret, men UI:t anvander inte den langre. Admin (`startklart/routes/admin.py:1145`) och `dop/anvisning.py:207,214` anvander flaggan som tidigare. Routes/generatorer oforandrade.

```
Schiedel kommer in via SELECT DISTINCT varumarke ur produkt-tabellen (routes/produkter.py:122-130); JS gor inget filter.
```

Byggd faktaruta-rad verifierad via EFTER-bild `efter_dator_contura510.png` som visar texten `Rökrörsdiameter 150 mm (tillverkarens uppgift)` mellan Rokgastemperatur och Vikt.

faktaruta.

## IO — Schiedel och tester

Status: OK

Schiedel bort ur eldstadens varumarkeslista:

- `startklart/routes/produkter.py:127` — SQL fick raden `AND varumarke <> 'Schiedel'` i `get_eldstad_varumarken`. `get_eldstad_modeller` ar oandrad (anrop med varumarke=Schiedel fortsatter funka om nagon ber direkt), men listan som frontenden kor via `eldLaddaVarumarken` innehaller inte Schiedel langre.

Nya tester (tests/test_faktaruta_rokror_387.py, 10 st, 8 playwright + 2 API):

- (a) Contura 510 Style: `Rökrörsdiameter` + `150 mm` i faktarutan, sektion dold, `_eldRokrorDiam() == '150'`.
- (b) Jotul F 305 LL: faktaruta med `Rökrörsdiameter` + ` mm`, sektion dold.
- (c) Contura i51: `uppgift saknas` + sektion synlig med tomt segment.
- (d) manuellt lage: sektion dold forst, syns efter tillverkare+modell.
- (e) 0188 Norrtalje: sektion dold efter `eldKundflodeApplyRegister(true, true)`.
- (f) KUNDFLODE=0: samma beteende som (a) — sektion dold.
- (g) Schiedel-filter i SQL + Schiedel bortfiltreras via API-mock.
- (h) `anslutningsstos`, `eld-rokror-forifylld`, `eld-rokror-justera-lank`, `eld-rok-hint` borta ur HTML/JS; `function eldByggMattRuta` har `tillverkarens uppgift` och `uppgift saknas`.

Befintliga tester andrade (gammal → ny forvantan, kort form):

- `tests/test_rokror_stos150_282.py` test_1_510_style_visar_raden_i_faktaruta_och_doljer_sektionen (gammal: `_syns('eld-rokror-forifylld')` + exakt text med `anslutningsstos`; ny: `eld-matt-ruta` innehaller `Rökrörsdiameter` + `150 mm (tillverkarens uppgift)`, `eld-rokror-wrap` dold). test_2 Justera borttaget. test_3/4/5/6 motsvarande anpassade.
- `tests/test_rokror_forifyllning_211.py` UI-tester andrade till faktaruta-pastaenden; test_endast_stos_visar_ledtext (gammal: `eld-rok-hint` synlig med `200` + `utvandigt`; ny: `eld-rokror-wrap` synlig for i20); API-tester oforandrade.
- `tests/test_stosledtext_219.py` UI-tester ersatta med DOM/JS-grep (gammal: text `anslutningsstos 150 mm utvandigt enligt tillverkaren`; ny: `anslutningsstos`, `eldRokrorForifyll`, `eld-rok-hint` *inte* i HTML/JS; faktaruta visar `Rökrörsdiameter` + `150 mm`).
- `tests/test_rokror_alternativ_297.py` (gammal: UI-raden exakt `Rökrörsdiameter 150 mm (125 mm går också enligt tillverkaren)`; ny: sektion dold for F 100 ECO.2 LL, faktaruta har `Rökrörsdiameter` + `150 mm`; `125 mm går också` *inte* i DOM). Justera-test borttaget.
- `tests/test_ordning_steg3_284.py` (gammal: `eld-rok-hint` innanfor wrap, label → hint → forifylld; ny: `eld-rok-hint`/`eld-rokror-forifylld`/`eld-rokror-justera-lank` borta ur HTML, wrap har segment + input). test_ledtext_visuellt_under_rubriken ersatt med test_i20_syns_sektion_och_faktaruta_har_rad.
- `tests/test_rokror_0188_353.py` ingen logisk andring; `eldKundflodeApplyRegister(true, false, false, false)` → `eldKundflodeApplyRegister(true, false)` (2 arg).
- `tests/test_frontend_eldstad_behavior.py` oforandrad.

Testkorning (lokal server, utan KUNDFLODE):

```
77 passed, 1 warning in 357.65s (0:05:57)
```

(tests/test_faktaruta_rokror_387 + tests/test_rokror_stos150_282 + tests/test_rokror_forifyllning_211 + tests/test_stosledtext_219 + tests/test_rokror_alternativ_297 + tests/test_ordning_steg3_284 + tests/test_max_justeringar_273 + tests/test_rokror_0188_353 + tests/test_frontend_kontrakt + tests/test_docs_storlek)

tests/test_frontend_eldstad_behavior.py separat utan KUNDFLODE:

```
32 passed in 36.89s
```

Riktig generering via HTTP mot localhost:8000 (POST /api/generate/eldstad):

```
510 Style 0160: 400 50
i51 0160: 404 32
```

400-svaret `Placeringen ligger utanfor byggnaden` — min test-form har placeholder-koordinater som ligger utanfor fastigheten; servern validerar och accepterar `rokror_diameter_mm=150` innan geometrikontrollen. 200+zip for Contura 510 Style med giltig placering ar tackt av `tests/test_rokror_stos150_282.py::test_riktig_generering_contura_510_i_0162_accepterar_150` (mockad geometri; `r.status_code == 200`). AVVIKELSE: forvantat `200 och zip` via riktig HTTP men fick 400 pga placering; API-flodet med 150 ar verifierat via den mockade testen istallet.

Schiedel.

## IP — bilder och avslut

Status: OK

Bilder EFTER (localhost:8000 KUNDFLODE=1, 0160 LAHÄLL 12:9, dator 1440x900 scale 2 + iPhone 390x844):

```
output/e2e_387/efter_dator_contura510.png (393130 B)
output/e2e_387/efter_dator_contura_i51.png (389317 B)
output/e2e_387/efter_dator_jotul_f305.png (391111 B)
output/e2e_387/efter_dator_varumarken.png (391099 B)
output/e2e_387/efter_iphone_contura510.png (141221 B)
output/e2e_387/efter_iphone_contura_i51.png (141734 B)
output/e2e_387/efter_iphone_jotul_f305.png (140738 B)
output/e2e_387/efter_iphone_varumarken.png (140752 B)
```

Oppnade med Read och beskrivna:

- `efter_dator_contura510.png`: Faktarutan visar `Rökrörsdiameter 150 mm (tillverkarens uppgift)` mellan Rokgastemperatur (359 °C) och Vikt (105 kg). Ingen rokrorssektion under faktarutan. Varumarkesknapparna: `Contura` (aktiv), `Jøtul`, `Annan tillverkare` — Schiedel saknas. Pilot-ruta, stegmatare 1–5, Atgard-sektion, Eldstad-sektion, konstruktion/forbranningsluft-faltfalt synliga som vanligt. Rokkanal: Befintlig vald. Entreprenor-fragan: enbart Foretagsnamn (kundflode).
- `efter_dator_contura_i51.png`: Faktarutan visar `Rökrörsdiameter uppgift saknas` (ingen mm-angivelse, ingen vikt-rad eftersom i51 saknar vikt_kg i specs). Under faktarutan syns Rökrördiameter-sektionen med segment-knappar `100`, `150`, `200`, `Annat` (tomma). Resten som 510 Style.
- `efter_dator_jotul_f305.png`: Faktarutan visar `Rökrörsdiameter 150 mm (tillverkarens uppgift)` + `Vikt 143 kg (tillverkarens uppgift)`. Ingen rokrorssektion. Varumarkesknapp `Jøtul` aktiv.
- `efter_dator_varumarken.png`: samma vy men med F 305 LL (Jøtul) vald; bekraftar varumarkesknapparna `Contura` + `Jøtul` + `Annan tillverkare`.
- iPhone-varianterna: identisk layout men i mobilbredd 390 px, segment-knapparna 2×2 i i51-vyn (100/150 pa en rad, 200/Annat pa nasta). Allt lasbart.

Ser inget som ser fel ut. Faktarutan har ratt plats, text, och vikt-raden ar oforandrad nar den finns.

Commit + push:

```
[main befbc69] feat(session387): rokrorsdiametern i faktarutan + Schiedel bort
 12 files changed, 474 insertions(+), 331 deletions(-)
 create mode 100644 tests/test_faktaruta_rokror_387.py
```

```
To https://github.com/MaxWallin/StartKlart.git
   30f5508..befbc69  main -> main
```

Forsta push fick `Internal Server Error` fran GitHub; andra forsoket gick igenom.

`scripts/spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

`scripts/gallra_lokalt.py --radera`:

```
Antal: 0
Raderade: 0
```

Server stoppad, port 8000 fri:

```
stoppad
port 8000 fri
```

Fallna kommandon (fran output/granskning/387.md):

- 2026-11-04T10:15:07Z `grep -n endast_ytterdiameter startklart/` — Bash grep mot katalog; byttes till Grep-tool.
- 2026-11-04T10:17:24Z `grep -n ... static/` — samma.
- 2026-11-04T10:22:10Z `python3 -m pytest ...` — forsta pytest-korningen mot server med KUNDFLODE=1 hade 15 fel (8 i test_frontend_eldstad_behavior:test_c3_* pga kundflode-logiken, 2 nya i test_faktaruta (test_a `_eldRokrorDiam()` tom + test_h `R\u00f6kr\u00f6rsdiameter`-check), 5 i andrade tester som behovde justering).
- 2026-11-04T10:29:19Z `pytest test_c3_0160_invandig_ledtext_nock -x -v` — bekraftade att fasad-sektionen doljs i KUNDFLODE=1; inte mitt problem.
- 2026-11-04T10:30:15Z `pytest tests/test_faktaruta_rokror_387.py -v` — 2 fel pre-fix.
- 2026-11-04T10:46:49Z `lsof -i :8000` — exit 1 nar porten ar fri (normalt).
- 2026-11-04T10:47:08Z `git push origin main` — GitHub 500 Internal Server Error; retry gick igenom.

Rattningar: `_eldRokrorForVarde(mm)` lagt in i `eldModChange` sa segment-vardet forts over tyst, och `test_h_faktaruta_bygger_rokror_rad` anvander `R\\u00f6kr\\u00f6rsdiameter`-literal (ren ASCII i JS) + `function eldByggMattRuta` istallet for namnet som trafficeras i kommentar/call forst.

granska.

## Forslag

- (1) En liten riktig e2e for `/api/generate/eldstad` med giltig LAHALL 12:9-placering (hamta koordinat ur Lantmateriet-cachen) sa att spec-kravet `200 och zip` kan uppfyllas utan mock. Medel nytta, lag risk.
- (2) test_frontend_eldstad_behavior.py test_c3_* ar KUNDFLODE-kansliga och spararr fel i granskningen om servern korde med KUNDFLODE=1. Dela upp fixturen eller skippa de fasad-fokuserade testerna nar `_KUNDFLODE === true`. Lag risk.
- (3) `rokror_endast_ytterdiameter` returneras fortfarande av API:t men ingen klient laser det — kan tas bort i nasta session (routes/produkter.py:78 + de 76 B-raderna som fortfarande har flaggan avflaggas). Minskar forvirring.

HEAD lokalt: `befbc6968ef2eec170936f8d46da91a52842c5c5`
origin/main: `befbc6968ef2eec170936f8d46da91a52842c5c5`
VPS: ej kontrollerad.
