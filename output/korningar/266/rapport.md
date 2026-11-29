# AVSLUTSRAPPORT — Session 266

## RZ — baslinje

```
HEAD: 59b43d9e8d46f83741ae6869d2ce2f24a43c7607
origin/main: 59b43d9e8d46f83741ae6869d2ce2f24a43c7607
BASLINJE anvander HEAD 59b43d9e8d46f83741ae6869d2ce2f24a43c7607
BASLINJE OK
output/ko/265/ innehaller: KLAR, KOR, PAGAR, fortsatt.md, prompt.md
```

Fore-skarmbilder i output/korningar/266/:
- fore_situationsplan_0160.png (eldstad, kopierad fran 268)
- fore_situationsplan_0162_rivning.png (rivning med axlar +6.589e6, titel 'MENJA :6', RIVES utanfor fastigheten — kopierad fran 268)

Nyckelord: BASLINJE. Status: OK.

## SA — bara PDF

**Lista generade filer per flode och format (fil:rad):**

Eldstad (`startklart/routes/eldstad.py`):
- `kundguide.pdf` (:1170) — PDF
- `situationsplan.png` (:810) — PNG internt (filtreras ur response)
- `situationsplan.pdf` (:816) — PDF (prefer i zip + _dokument)
- `kontrollplan_eldstad.pdf` (:830) — PDF
- `planritning_inomhus.png` (:841) — PNG internt (filtreras ur response)
- `planritning_inomhus.pdf` (:850) — PDF
- `fasadritning_N.pdf` (:869, :894) — PDF (konverteras fran PNG/JPG vid uppladdning)
- `prestandadeklaration_eldstad.pdf` (:931), `prestandadeklaration_skorsten.pdf` (:937) — PDF
- `kontrollplan.pdf`/`konstruktionshandling.pdf` (:916) — PDF
- `foto_N.jpg` (:967, 970) — kundens uppladdning (ej genererad)
- `fullmakt.pdf` (:984, :996) — PDF (bara OMBUDSMODELL='startklart', ej i piloten)

Rivning (`startklart/routes/rivning.py`):
- `guide_rivning.pdf` (:115) — PDF
- `situationsplan.pdf` (ny, :260) — PDF (var `.png`)
- `kontrollplan_rivning.pdf` (:184) — PDF
- `rivningsplan.pdf` (:142) — PDF
- `materialinventering.pdf` (:163) — PDF
- `fasad_foto_N.{pdf|png|jpg|jpeg}` (:278) — kundens uppladdning

**Zip (`startklart/zip_handlingar.py`):** `_RIVNING_PLAN` rad 23 andrad `situationsplan.png` -> `situationsplan.pdf`. Rivningens zip-arcnames nu: `Guide_rivning.pdf`, `1_Situationsplan.pdf`, `2_Kontrollplan_rivning.pdf`, `3_Rivningsplan.pdf`, `4_Materialinventering.pdf`, `5_Fasadfoto_N.{ext}`.

**Nedladdningslankar / sista sidans lista:** eldstad-routens svarsfalt `files` filtreras i `startklart/routes/eldstad.py:998-1004` sa `.png` med samma stem som en `.pdf` tas bort (`situationsplan.png`, `planritning_inomhus.png` levereras aldrig ut). Montorsflodet (KUNDFLODE=0) orort.

**Kundguidens texter:** kundguide.py/kundguide_rivning.py har INGA `.png`-textstrangar — filnamn kommer ur `zip_filnamn` som nu listar PDF.

**Bevis zip-listor fore/efter:**

Fore (session 268 output/ko/268/granskning.md / tests before fix): rivning zip = `['1_Situationsplan.png', '2_Kontrollplan_rivning.pdf', ...]`.

Efter (tests nu):
```
tests/test_rivning_zip_229.py::test_rivning_entries_lov_med_fasadfoto PASSED
  arcnames == ['1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf', '4_Fasadfoto_1.jpg', '5_Fasadfoto_2.pdf']
tests/test_rivning_nedladdning_229.py::test_rivning_zip_endpoint_lov PASSED
  data['files'] == ['1_Situationsplan.pdf', '2_Kontrollplan_rivning.pdf', '3_Rivningsplan.pdf']
```

Eldstad 0160 PDF `situationsplan.pdf` renderas med samma `_draw_situ_content` som PNG (identiskt innehall, skalenlig A4).

Nyckelord: PDF. Status: OK.

## SP — rivningens situationsplan som eldstadens

**(a) Utredning + rattning (byggnad utanfor fastigheten):** `scripts/verifiera_gra_268.py:122-128` skickar `byggnad_lat=59.4, byggnad_lon=18.0` (koordinat lanta fran fastighetens riktiga lage). `startklart/routes/rivning.py:214` kallade `lm.find_byggnader_near(bygg_path, fastighet['bounds'])` som returnerar byggnader inom ett bbox+30m buffer — alltsa inte garanterat pa fastighetens polygon. Rad 220-227 valde narmaste byggnad till lat/lon utan att kolla om byggnaden overlappade fastigheten; servern avvisade inte. **Fix (rad 213-230):** `within_byggnader = lm.find_byggnader_within(bygg_path, fastighet['geometry'])` anvands for valet; `byggnader = lm.find_byggnader_near(...)` behalls for att visa grannbyggnader pa kartan. Om inga byggnader ligger pa fastigheten → `HTTPException(400, 'Ingen byggnad hittades pa fastigheten — valj en byggnad som ligger pa fastigheten')`.

**(b) Samma layout som eldstadens:** `startklart/routes/rivning.py:257` kallar nu `_gen_splan_pdf` (`generate_situationsplan_pdf`, samma funktion som eldstadens) med `mode='rivning'` och `riva_poly=riva_poly`. Delad `_draw_situ_content` renderar ljusgra bakgrund, legend och RIVES-markering utan axlar; `_gen_splan_pdf` lagger till skalraden `Skala 1:N (A4)` i nedre vanstra hornet och sparar som PDF.

**(c) Titelformat:** `beteckning=_fastighet` dar `_fastighet = _full_beteckning(trakt, block, enhet, _KN.get(kommun_kod, ''))`. `full_beteckning` (`startklart/utils/beteckning.py:4-23`) returnerar `kommun trakt enhet` nar block ar tomt (' ', '', 'nan', 'none') — MENJA 6 → `'Danderyd Menja 6'`. Nar block finns → `'Danderyd Menja 6:9'`.

**Bevis (efter):**

```
rivning status=200
situationsplan.pdf genererad -> output/korningar/266/efter_situationsplan_0162_rivning.png
Titel: 'Situationsplan - Rivning - Danderyd Menja 6'
Skalrad: 'Skala 1:500 (A4)'
RIVES-markering innanfor fastighetsgransen
Inga axlar/offset
```

```
eldstad status=200
situationsplan.pdf -> output/korningar/266/efter_situationsplan_0160.png
Titel: 'Situationsplan - Eldstad/Rokkanal - Taby Lahall 12:9'
Skalrad: 'Skala 1:500 (A4)'
```

Nyckelord: RIVES. Status: OK.

## SB — avslut

**Hela sviten:**
```
2624 passed, 5 skipped, 59 warnings in 1779.70s (0:29:39)
```

**Diff per fil:**
```
STATUS.md                                  | 24 ++++++++++++------------
docs/status_arkiv.md                       | 12 ++++++++++++
startklart/routes/eldstad.py               |  8 +++++++-
startklart/routes/rivning.py               | 23 ++++++++++++++++-------
startklart/zip_handlingar.py               |  4 ++--
tests/test_guide_rivning_fasadfoton_248.py |  2 +-
tests/test_guide_rivning_rattning_246.py   |  2 +-
tests/test_kundguide_rivning_244.py        |  2 +-
tests/test_materialinventering_235.py      |  8 ++++----
tests/test_rivning_fasad_foto.py           | 10 ++++++++--
tests/test_rivning_nedladdning_229.py      |  4 ++--
tests/test_rivning_zip_229.py              |  8 ++++----
12 files changed, 70 insertions(+), 37 deletions(-)
```

**Teststorleksvakt:**
```
tests/test_docs_storlek.py: 5 passed in 0.09s
STATUS.md: 17435 bytes (grans 20000)
```

**Commit:** `b9a34e3 feat(session266): rivningens situationsplan som PDF (samma layout som eldstadens) + PNG filtreras ur eldstads response-files` (STATUS.md i samma commit).

**Push:** `59b43d9..b9a34e3  main -> main`.

**Spegla docs:**
```
Speglat 35 filer till /Users/max/StartKlart/output/docs
```

**Server:** stoppad (bash scripts/server.sh status = `stoppad`, port 8000 fri).

**Granska:** `scripts/granska.py --session 266 --bas 59b43d9` -> `output/granskning/266.md`. Rapporten aven kopierad till `output/korningar/266/rapport.md` och `output/korningar/266/granskning.md`.

**Fallna kommandon (ur granskning):**
- 2026-10-24T18:40:31Z (python3 scripts/verifiera_gra_268.py — fel: `ModuleNotFoundError: No module named 'startklart'`, saknade PYTHONPATH)
- 2026-10-24T18:40:35Z (python3 -c exec(open(...)) — fel: `NameError: __file__ not defined`, test av miljoflagga)
- 2026-10-24T18:40:40Z (env PYTHONPATH=... python3 scripts/verifiera_gra_268.py — fel: `PIL.UnidentifiedImageError`, script forsokte lasa den nya PDF:en som PNG efter att rivningens output andrats till PDF; sjalva genereringen (rivning + eldstad) lyckades 200 OK)

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## HEAD lokalt / origin / VPS

```
HEAD lokalt : b9a34e39c482feca6fbccc88003bc97ceac26b3f
origin/main : b9a34e39c482feca6fbccc88003bc97ceac26b3f
VPS         : ej kontrollerad
```

## Forslag

1. `scripts/verifiera_gra_268.py` bor uppdateras: (a) satta `sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))` for att inte krava `PYTHONPATH`, (b) hantera `.pdf`-utdata fran rivningens situationsplan via `_pdf_till_png` i stallet for `shutil.copy`. Nytta: scriptet gar att kora direkt; risk: ingen (verktyg).
2. En hook som varnar nar `nedladdningslankar`/`rel`-fallt i e-tjansters response innehaller `.png`-filer skulle fanga regressioner mot regeln "Kunden far alltid PDF" (CLAUDE.md). Nytta: snabb feedback om nagon lagger till ny PNG customer-facing; risk: ingen (test).
3. `scripts/verifiera_gra_268.py` saknar bevis for 0117 (lov) som specen ber om zip-listor for. En utokning till alla fyra pilotkommuners rivningsflode skulle ge full tackning. Nytta: bevis for alla pilotkommuner; risk: ingen (verktyg).
