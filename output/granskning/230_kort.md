# Kort granskning session 230

## COMMITS
a0b28e9 docs: uppdatera CLAUDE.md och STATUS.md
486e4e2 feat(session230): rivningsflodet - foton som eget 'Bilder'-steg

## FALLNA KOMMANDON
- 2026-10-20T23:34:04Z exit=2 python3 scripts/baslinje.py
- 2026-10-20T23:44:19Z exit=1 python3 -m pytest tests/test_rivning_fotosteg_230.py -v
- 2026-10-20T23:45:34Z exit=1 python3 -m pytest tests/test_rivning_fotosteg_230.py::test_browser_bilder_steg_natverkslast_oforandrat -v
- 2026-10-20T23:47:00Z exit=1 python3 -m pytest tests/test_rivning_bedomning_227.py::test_rivning_bedomning_kombi\[utanfor+kultur-False-False-True-lov
- 2026-10-20T23:49:27Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T23:50:24Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T23:50:58Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-21T00:40:35Z exit=1 pgrep -f python3 -m pytest tests/
- 2026-10-21T00:41:12Z exit=1 pgrep -f python3 -m pytest tests/ -q
- 2026-10-21T01:48:59Z exit=1 python3 -m pytest tests/test_rivning_fotosteg_230.py tests/test_rivning_bedomning_227.py tests/test_rivning_pilotruta_22
- 2026-10-21T01:57:07Z exit=1 python3 -m pytest tests/test_rivning_bedomning_227.py::test_rivning_bedomning_kombi\[utanfor+lovfri+kultur-False-True-Tr
- 2026-10-21T03:42:24Z exit=1 python3 -c import time\; time.sleep\(300\)
- 2026-10-21T03:47:50Z exit=1 lsof -ti:8000
- 2026-10-21T03:48:51Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_rivning_fotosteg_230.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MK — baslinje
Status: OK. Nyckelord: BASLINJE.
## ML — eget steg
Status: OK. Nyckelord: Bilder.
## MM — kontroll
Status: OK. Nyckelord: e2e_230.
## MN — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. **Playwright `networkidle` → `domcontentloaded`** i alla rivning-/eldstad-tester som gör `p.goto(_URL)`: `networkidle` väntar på att allt nätverk ska lugna sig, men Leaflet/OpenStreetMap-tiles håller nätverksaktiviteten vid liv. Byte till `domcontentloaded` eller `load` skulle rädda majoriteten av de 37 kvarvarande flaky-testerna. Nytta hög, risk låg (tester väntar lite kortare men hittar DOM lika väl).
2. **Fixture för `_sync_playwright` + browser launch i `tests/conftest.py`** (session 116 noterade att det saknas): varje test gör egen `browser.launch(channel='chrome', headless=True)` vilket skapar + stänger Chromium 60+ gånger per svitkörning. En session-scoped fixture skulle halvera svittiden (~30 min → ~15 min) och minska Chrome-startflakighet.
3. **Hoppa över Bilder-steget för anm-fallet** (utanför detaljplan, inget särskilt — docs saknar `situationsplan`): nu syns en tom Bilder-ruta med texten "Rivningen kräver inga foton"; bättre vore att låta `wizStep(4)` → `wizStep(5)` när `#rv-fasad-foto-sec` är dolt, så användaren slipper onödigt klick. Risk: `test_rivning_bedomning_227` förväntar att `btn-gen` syns efter `renderBedomning` i anm-fallet — logiken behöver justeras att visa `btn-gen` på wp3 i stället.
