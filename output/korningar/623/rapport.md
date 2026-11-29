# Session 623 - Luleå/Åre: konstruktionshandling + fastighetsnamn ur LM

## AWL - konstruktionshandling i profilen

Status: OK

Lade `konstruktionshandling` i kommunprofilen:

- `startklart/data/kommuner/2580.json`: faltet `ovriga.dokument` = `["konstruktionshandling"]` (var `[]`).
- `startklart/data/kommuner/2321.json`: nytt falt `konstruktionshandling` (etikett `Konstruktionshandling`, `lage=valfri`, `skalor=null`).

For att guide/mejl ska spegla zip:en lade jag motsvarande `logiska_nycklar` i byggr-profilerna:

- `startklart/data/byggr/2580.json`: `Övriga bilagor` -> `logiska_nycklar = ["konstruktionshandling"]`.
- `startklart/data/byggr/2321.json`: nytt falt `Konstruktionshandling` (`lage=valfri`, `logiska_nycklar=["konstruktionshandling"]`).

Åre DoP rokror ar redan `kravs` i 2580-/2321-profilen (ingen kodandring). Vagen fran spec till kundtext/guide:

- `startklart/data/kommuner/2321.json: eldstad.dop_skorsten.niva = "kravs"` (laggs via `rules/kommunkrav.py:krav_for`).
- Nivan styr `startklart/mejl/upload.py:_handling_niva` -> `_injicera_saknade` lagger raden i `upload_rader` (guide) + `saknade_handlingar` (resultatsida/mejl).
- Bevis: ett Åre-flode utan dop_skorsten gav saknas-raden:

```
HTTP 200
warnings: [
  "Prestandadeklaration skorsten saknas"
]
saknade: [
  {
    "nyckel": "dop_skorsten",
    "etikett": "Prestandadeklaration skorsten",
    "niva": "kravs",
    "text": "Prestandadeklaration skorsten saknas"
  }
]
```

Bevis (tung eldstad 450 kg, utanpaliggande, konstruktionshandling bifogad) - zip-innehall per kommun:

```
--- 2580 ERSNAS 18:22 ---
  kundguide.pdf
  1_Planritning.pdf
  2_Fasadritning.pdf
  3_Prestandadeklaration_eldstad.pdf
  4_Prestandadeklaration_skorsten.pdf
  5_Konstruktionshandling.pdf

--- 2321 LIEN 3:18 ---
  kundguide.pdf
  1_Situationsplan.pdf
  2_Planritning.pdf
  3_Fasadritning.pdf
  4_Prestandadeklaration_eldstad.pdf
  5_Prestandadeklaration_skorsten.pdf
  6_Konstruktionshandling.pdf
```

Utan bifogad konstruktionshandling (2321, tung eldstad, utanpaliggande):

```
HTTP 200
warnings: [
  "Konstruktionshandling saknas — bifoga konstruktionshandling för tung eldstad / utanpåliggande skorsten",
  "Tung eldstad (>400 kg) — konstruktionshandling kan krävas"
]
```

PNG-bilder (sida 1 av bilageforteckningen i kundguiden):

- `/Users/max/StartKlart/output/korningar/623/2580_bilageforteckning_sida1.png`
- `/Users/max/StartKlart/output/korningar/623/2321_bilageforteckning_sida1.png`

## AWM - fastighetsnamn ur Lantmateriet

Status: OK

Andring i `startklart/routes/eldstad.py`:

- Rad 895: lade `_trakt_lm = fastighet.get('trakt') or trakt` och anvander `_trakt_lm` i `_full_beteckning` (var `trakt`).
- Rad 1463: `_fastighet_versaler = _full_beteckning(_trakt_lm, block, enhet, '').upper()`.

Grep bekraftade att dessa tva stallen var de enda med `_full_beteckning(trakt, ...)` i `routes/eldstad.py`. Generatorerna (`generate_kontrollplan_eldstad`, `generate_planritning_inomhus`, `_gen_plan_pdf`, `generate_etjanst_underlag`, `_gen_kundguide`) tar emot `beteckning=_fastighet`, och `_fastighet` ar nu LM-baserad -> ingen ytterligare andring behovs for eldstadsflodet. (Rivning/materialinventering har kvar inmatning i dag; ligger utanfor AWM-spec.)

Bevis - LAHALL 12:9 med mock-LM `trakt='Lahäll'`, `kommunnamn='Täby'`. Pypdf-text ur paketet:

```
kundguide.pdf          hits: ['Lahäll 12:9', 'Lahäll 12:9']
kontrollplan_eldstad.pdf hits: ['Lahäll 12:9']
etjanst_underlag.pdf   hits: ['Lahäll 12:9']
situationsplan.pdf     hits: ['Lahäll 12:9']
```

PNG-bild av situationsplanens namnruta:

- `/Users/max/StartKlart/output/korningar/623/lahall_situationsplan_namnruta.png`

Ny testfil `tests/test_fastighetsnamn_lm_623.py` med fyra tester (full_beteckning + fallback + versaler + `_hamta_fastighet_c`-mock).

## AWN - prova

Status: OK

Per fil (passed/skipped/failed):

```
tests/test_fastighetsnamn_lm_623.py           -> 4 passed
tests/test_grundprofil_620.py                 -> 6 passed
tests/test_kommunprofil_2580_596.py           -> 17 passed
tests/test_kommunprofil_2321_615.py           -> 20 passed
tests/test_frontend_kontrakt.py               -> 10 passed
tests/test_beteckning.py                      -> 15 passed
tests/test_beteckning_format.py               -> 6 passed
tests/test_beteckning_stickprov.py            -> 4 passed
tests/test_bilagor.py                         -> 17 passed
tests/test_eldstad_bristlista.py              -> 32 passed
tests/test_etjanst_lank_x3.py                 -> 33 passed
tests/test_fasad_niva.py                      -> 5 passed
tests/test_frontend_eldstad_behavior.py       -> 32 passed  (KUNDFLODE=1-server)
tests/test_frontend_sektioner.py              -> 35 passed
tests/test_kh_en15250_201.py                  -> 7 passed
tests/test_kh_kundflode_522.py                -> 7 passed   (KUNDFLODE=1-server)
tests/test_kommunnamn_241.py                  -> 5 passed
tests/test_kommunprofil_571.py                -> 4 passed
tests/test_kommunspecifika_handlingar_602.py  -> 17 passed
tests/test_konstruktionshandling_regel.py     -> 5 passed
tests/test_kundguide_j2.py                    -> 35 passed
tests/test_mejl_facit.py                      -> 47 passed
tests/test_mejl_vs_guide_x2.py                -> 24 passed
tests/test_observera_ordning.py               -> 36 passed
tests/test_officiellt_namn_595b.py            -> 5 passed
tests/test_plan_skala_602b.py                 -> 3 passed
tests/test_raknare_f2.py                      -> 1 passed, 1 skipped
tests/test_resolve_vikt.py                    -> 5 passed
tests/test_resolver.py                        -> 15 passed
tests/test_resultat_fasad_m4.py               -> 1 passed   (KUNDFLODE=1-server)
tests/test_rivning_pilot_223.py               -> 4 passed
tests/test_skordare_621.py                    -> 17 passed
tests/test_sma_x5.py                          -> 3 passed
tests/test_zip_i_guide_och_mejl.py            -> 11 passed
```

Fas A totalt (33 filer utan Playwright-server): `449 passed, 40 skipped`.

Fas B (Playwright-tester mot lokal `KUNDFLODE=1`-server, mock-mejl): `40 passed` (test_kh_kundflode_522 + test_frontend_eldstad_behavior + test_resultat_fasad_m4).

HELA SVITEN KORS INTE.

## AWO - avslut

Status: OK

Commits pa main:

```
2adf63b Konstruktionshandling i 2580/2321 profiler (623 AWL)
fb207d8 Fastighetsnamn ur Lantmateriet (623 AWM)
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   9a16460..fb207d8  main -> main
```

Nyckelord: `konstruktionshandling` (AWL), `Lahäll` (AWM), `passed` (AWN), `SAMLAT` (AWO).

## Forslag

- Rivning/materialinventering anvander fortfarande inmatad trakt i `full_beteckning` (`startklart/routes/rivning.py:117` + `:273`, `generators/rivningsplan.py`, `generators/materialinventering.py`). Samma rattning som AWM bor goras dar om rivning-flodet utokas till en kommun med å/ä/ö i trakten.
- `generate_fullmakt` (`startklart/routes/eldstad.py:1272`) far fortfarande inmatad `trakt`. Pilotens OMBUDSMODELL='ingen' -> ej aktuell; byt till `_trakt_lm` nar ombudsflodet gar igen.
- `test_kommunprofil_571.py` ar en sparrtest mot fixturen `tests/fixtures/kommunprofil_baslinje_571.json`. Varje gang en kommunprofil andras maste fixturen uppdateras manuellt. Overvag ett hjalpskript `scripts/uppdatera_baslinje_571.py` sa att folk inte ravagar runt sparren.

## HEAD

- HEAD main lokalt: `fb207d8`
- origin/main: `fb207d8`
- `git branch --show-current`: `main`
- VPS ej kontrollerad.

SAMLAT
