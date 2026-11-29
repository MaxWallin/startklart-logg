# Session 495 — Kartlaggning: cc-avstand skiljer i fasadsteget vs i PDF:en

Dagsession pa main, ingen kodandring, ingen deploy. Reproducerar fyndet fran
494: UI visade `Avstand cc skorsten–nock 4,05 m` (steg 4 fasad), PDF:en ur
samma generering visade `Avstand cc skorsten–nock 3,75 m`.

## Fynd ur produktionskorningen 494

- `output/e2e_prod_494/resultat.json` -> `fasad_text` innehaller `Avstand cc
  skorsten–nock 4,05 m` (dator och iPhone, UI-texten ur
  `#eld-fasad-sec`).
- `3_Fasadritning.pdf` ur zip -> `Avstand cc skorsten–nock 3,75 m` (text
  utdragen med pypdf i `output/kartlaggning_495/mat_pdf.py`).
- Byggnad: Taby Lahall 12:9 huvudbyggnaden, Contura i8 + Premodul 150
  invandig, eldstaden placerad narmast ostra ytterväggen (lang_a) och gav_b
  (soder), sadeltak, vagghojd 2,7 m, taklutning 27°, fall 2.

## Vem raknar vad

Klienten raknar inget cc-varde sjalv. Texten i `#eld-fasad-sec`
(`static/js/eldstad.js:2383`) kommer fran `_eldFasadGenomforing.avstand_cc_nock_m`
som sattes av svaret pa `/api/eldstad/fasad_forhandsvisning`
(`eldstad.js:2600-2603`). PDF:en skrivs ur `/api/generate/eldstad`.

Bada endpointerna gar via samma raknare:
`startklart/routes/eldstad.py:_bygg_fasad_dict` ->
`startklart/generators/fasadritning.py:rita_fasadritning` ->
`_berakna_nvi_info` ->
`startklart/rules/nvi3000.py:avstand_till_nock_m` som for sadeltak ar
`abs(skorsten_y_m - bredd_m/2)`.

Skilnaden ligger inte i raknaren utan i att `/api/generate/eldstad`
**klampar placeringen mot inre linjen** (yttervaggens inkantslinje) innan den
ropar `_bygg_fasad_dict`, men `/api/eldstad/fasad_forhandsvisning` gor det
inte.

## Skillnaden rad for rad (fil:rad, 2026-11-11, origin/main `1b24eae`)

| Falt | fasad_forhandsvisning (UI) | generate/eldstad (PDF) | Skillnad | Orsak |
| --- | --- | --- | --- | --- |
| placement_x | ex 10,43 m (ur UI) | 9,80 m (klampad) | -0,63 m | `klampa_till_inre` i `startklart/routes/eldstad.py:852-858` |
| placement_y | 1,60 m | 2,11 m (klampad) | +0,51 m | same |
| skorsten_x_m | 12,32 m (max av OBB-projektion, cappad vid `bl=12,4`) | 11,69 m | -0,63 m | fran klampad placering |
| skorsten_y_m | 0,17 m | 0,69 m | +0,52 m | fran klampad placering |
| avstand_cc_nock_m | 4,18 m (`abs(0,17-4,35)`) | 3,66 m (`abs(0,69-4,35)`) | -0,52 m | formelns ingangsvarde skiljer |

Siffrorna ovan kommer fran `output/kartlaggning_495/reproducera.py`
(lokal raknarkod, utan HTTP), som:

- byggnad: `byggnad_matt(LAHALL_SW)` -> langd=12,4 bredd=8,7 (samma
  polygon som `tests/test_skorsten_sida_484.py:39-46`),
- UI-placement: ostligast inre punkt pa grov grid (samma heuristik som
  `scripts/e2e_prod_494/kor.py:klicka_canvas_oster`),
- PDF-placement: UI-placering + `auto_riktning_grad` +
  `klampa_till_inre` (samma kod som `startklart/routes/eldstad.py:844-858`).

Produktionens delta (0,30 m) och den lokala reproduktionens delta
(0,52 m) skiljer sig i magnitud, inte i mekanism. Delta beror pa hur djupt
klampa_till_inre maste flytta den exakta pixelgriden som UI-koden valde
som placering; produktionen hamnade narmare den inre linjen innan klamp.

## Vilket varde ar ratt enligt ritningens geometri

Fasadritningen i PDF:en ritar skorstenen dar genomforing `_px, _py` ligger
— alltsa den klampade positionen. Textraderna "Avstand cc skorsten–nock
3,75 m" och "Skorsten over nock -0,59 m" bada laser sa:
`sk_topp_m = nock + skorsten_over_nock_m` sattes med
`takbelaggning_hojd(py)` pa samma klampade `_py`. Det betyder att
**3,75 m i PDF:en matchar faktiskt ritade geometri**, medan 4,05 m i UI
ar ett varde raknat pa en placering som aldrig kommer att ritas.

Samma varde syns i fasadens planskiss (plan-info bbox lagges pa `_px, _py`)
och i en eventuell sneddragning (`skorsten_genomforing.genomforing`),
sa alla PDF-sidor som visar skorstenens lage utgar fran den klampade
positionen, inte UI:ets ovariga koordinater.

## Forslag till rattning (ingen kod andras i denna session)

**Rattning (minsta mojliga):** lat `fasad_forhandsvisning`-routen i
`startklart/routes/eldstad.py:1395-1420` kalla `klampa_till_inre` pa
samma satt som `api_generate_eldstad` innan den bygger `_d_fasad`:

- fange `eld_riktning_grad` ur form-faltet om det skickas, annars fall
  tillbaka pa `auto_riktning_grad(_local_poly, ...)`,
- bygg `_local_poly = translate(target_poly, -bounds[0], -bounds[1])`,
- kor `klampa_till_inre(_local_poly, placement_x, placement_y,
  riktning_grad=rg)` och ersatt `placement_x, placement_y` med returen,
- resten av routen (kontroll av `buffer(0.5)`, `_bygg_fasad_dict`,
  `_rf(_d_fasad)`) blir oforandrat.

Da far UI och PDF **exakt** samma `avstand_cc_nock_m`, eftersom bada
gar in i `rita_fasadritning` med identiska `skorsten_x_m`/`skorsten_y_m`.
En kalla for vardet: i princip finns den redan
(`rita_fasadritning` -> `_avst_cc_nock_m`), men bada routesteg maste
mata samma placering.

**Test:** nytt enhetstest som ropar `/api/eldstad/fasad_forhandsvisning`
och `/api/generate/eldstad` med samma polygon och samma pre-klamp
`placement_x/y` nara ytterväggen (t.ex. Lahall 12:9 + ostligast punkt
ur `tests/test_skorsten_sida_484.py:_poly`), laser `meta.avstand_cc_nock_m`
ur svaret respektive ur `fasadritning_meta.json` i proj_dir, och falle om
de skiljer sig over 0,01 m. Det ar samma modell som
`tests/test_steg4_rader_414.py:_bygg` anvander, sa storleken blir cirka
90 rader. Testet skulle ha fangat 494:s fynd.

**Storlek:** 1 route-paragraph (6-8 rader) + 1 ny testfil (~90 rader).

**Vad som inte andras:** raknarkoden (`nvi3000.avstand_till_nock_m`,
`_berakna_nvi_info`), klienten (klienten behover inte andras eftersom den
endast laser svaret), PDF-generatorn. "Skorsten over nock -0,59 m" ar
`skorsten_over_nock_m` ur beraknat flow (fall 2, mynningen ligger under
nocken) och lamnas till Max som beslut.

## Referenser

- `output/kartlaggning_495/reproducera.py` — local repro, UI vs PDF.
- `output/kartlaggning_495/mat_pdf.py` — hamtar cc-raden ur produktionens
  `3_Fasadritning.pdf`.
- `output/kartlaggning_495/resultat.json` — strukturerad data ur repro.
- `output/e2e_prod_494/resultat.json` + `output/e2e_prod_494/paket.zip`
  (3_Fasadritning.pdf) — kalla fran 494.

Nyckelord: granska.
