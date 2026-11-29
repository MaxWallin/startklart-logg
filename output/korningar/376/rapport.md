# AVSLUTSRAPPORT — Session 376

## HC — stegmataren fem steg (FEMSTEG)

`static/js/wizard.js:57-66` — `eldStegmatareSynka()` grundar nu synligheten av Fasad-steget på `_KUNDFLODE === true` istället för `eldFasadStegAktivt()`. Returnerar `femStegVisas` (true vid KUNDFLODE=1). `eldWizStep` fick två värden: `femStegVisas` styr numreringen (handlStep=5), `fasadPanelAktivt` styr om `eldp4f` öppnas. HTML oförändrad (JS styr display:none). `static/js/eldstad.js:2077` — efter generering `eldWizStep(_KUNDFLODE === true ? 5 : 4)`.

Playwright-tester (lokal server) i `tests/test_justeringar_376.py`:
```
tests/test_justeringar_376.py::test_a_fem_steg_under_kundflode[viewport0] PASSED [ 16%]
tests/test_justeringar_376.py::test_a_fem_steg_under_kundflode[viewport1] PASSED [ 33%]
tests/test_justeringar_376.py::test_b_fyra_steg_under_kundflode_0 PASSED [ 50%]
```

Bilder i `output/e2e_376/`:
```
steg1_dator.png     (1280x900, KUNDFLODE=1 — 5 prickar: Fastighet(1), Uppgifter(2), Planritning(3), Fasad(4), Handlingar(5), prick 1 aktiv)
steg2_iphone.png    (390x844,  KUNDFLODE=1 — 5 prickar, prick 2 Uppgifter aktiv)
steg4_fasad_dator.png (1280x900 — 5 prickar, prick 4 Fasad aktiv, eldp4f-panel öppen med fasadritning + förhandsvisning)
```

FEMSTEG. Status: OK.

## HD — sektionen Fastighet bort (FASTIGHET)

`static/index.html:544-548` — hela `<div class='wiz-card'>` med `section-label` 'Fastighet' och `<p id='eld-fastighet-summary'>` borttagen. `static/js/eldstad.js:352-360` — JS-blocket som satt `sumEl.textContent` borttaget.

Grep verifierar att `eld-fastighet-summary` inte finns kvar i produktionskod:
```
startklart/ ingen trä ff
static/     ingen trä ff
scripts/    ingen trä ff
tests/      ingen trä ff
```

Enhetstest:
```
tests/test_justeringar_376.py::test_c_steg2_saknar_fastighetssektion PASSED [ 66%]
```

Steg 2-screenshoten (`steg2_iphone.png`) visar att efter ATGARD-sektionen går vi direkt till ELDSTAD-sektionen — ingen Fastighet-ruta emellan.

FASTIGHET. Status: OK.

## HE — granspunkter bort (GRANSPUNKT)

`startklart/generators/situationsplan.py:185-189` — Layer 3 (`if granspunkter: ax.plot(gpx, gpy, 'r^', markersize=6, zorder=3)`) borttagen. Hamtningen (`lm.find_granspunkter` + `_granspunkter_c` i routes) ligger kvar — den används av fyra routes (eldstad, rivning, attefall, solceller) och behövs för att tester som patchar `_granspunkter_c` fortsätter fungera. Datan går nu bara ritas vidare till `_draw_situ_content` men ritas inte.

Enhetstester (PyMuPDF `get_drawings`):
```
tests/test_justeringar_376.py::test_d_situationsplan_saknar_roda_trianglar PASSED [ 83%]
tests/test_justeringar_376.py::test_e_situationsplan_ritar_inte_granspunkter_i_koden PASSED [100%]
```

Bilder i `output/e2e_376/`:
```
situationsplan_0160.png     (Nybyggnad LAHALL 12:9 — röd fastighetsgräns + ny blå byggnad + grå befintlig; inga röda trianglar i hörnen)
situationsplan_rivning.png  (Rivning MARUM 8:32 — röd fastighetsgräns + streckad röd byggnad RIVES; inga röda trianglar)
```

GRANSPUNKT. Status: OK.

## HF — tester, bilder, avslut (granska)

Berörda tester (lokal server, `-q -rs`):
```
tests/test_justeringar_376.py tests/test_nummerfalt_347.py tests/test_stegmatare_rokkanal.py \
tests/test_fasad_forhandsvisning.py tests/test_frontend_kontrakt.py \
tests/test_rivning_byggval_situationsplan_277.py tests/test_gra_karta_263.py \
tests/test_kartram.py tests/test_docs_storlek.py

...........................................................              [100%]
59 passed, 6 warnings in 196.67s (0:03:16)
```

0 failed, 0 nya skip.

Tillåtna teständringar:
- `tests/test_nummerfalt_347.py` — läser trakt/block/enhet-inputfält + `eldData.byggnader.length` istället för `eld-fastighet-summary`.
- `tests/test_stegmatare_rokkanal.py` — nytt kontrakt: alltid 5 steg under KUNDFLODE=1 oavsett rökkanalval.
- `tests/test_fasad_forhandsvisning.py` — nytt test `test_html_har_fem_stegmatare_prickar`.
- `scripts/snapshot_161.py` — använder `style.display` i stället för `offsetParent` för synlighetscheck.

Nytt test: `tests/test_justeringar_376.py` (6 tester).

STATUS.md 376 överst, session 373 flyttad till `docs/status_arkiv.md` överst. `Senast uppdaterad: 2026-11-03 (session 376)`. STATUS.md `15764 B`.

Commit och push:
```
[main 13819c6] feat(session376): fem steg, steg 2 utan fastighet, inga granspunkter
 11 files changed, 277 insertions(+), 62 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   3bea080..13819c6  main -> main
```

`spegla_docs.py` → `Speglat 36 filer till /Users/max/StartKlart/output/docs`.
`server.sh stop` → `stoppad`.
`granska.py --session 376 --bas 3bea08051fd1f104c85e09bebb67847df74f6332` → `SKREV /Users/max/StartKlart/output/granskning/376.md`.

Fallna kommandon under session:
- 2026-11-03T16:26:17Z exit=2 (`grep -ln eld-fastighet-summary ... /startklart /static /scripts` — exit 2 för att argumenten var mappar, kördes senare som ren `Grep`-sökning utan träff).

VPS: ej kontrollerad.

granska. Status: OK.

## Förslag

- Flytta `_granspunkter_c` + `lm.find_granspunkter`-anropen ur routes nu när datan inte används någonstans — ger kortare parallellrunda och minskar koppling till Lantmäteriets GPKG-läsning. Risk: fler tester som mockar `find_granspunkter` behöver uppdateras (`test_gra_karta_263.py` patchar `_granspunkter_c`), så kräver egen beteckning med utökade tillåtna teständringar.
- Session 376:s screenshot av steg 2 (iPhone) visar hela Entreprenör-sektionen (ORG.NR, KONTAKTPERSON, TELEFON, E-POST). Session 374:s produktionsbilder visar bara Företagsnamn eftersom `eldKundflodeApplyFalt` kördes efter `/api/actions/kommunkrav/0160`. Hjälpscriptet `output/e2e_376/ta_bilder.py` kallar `eldWizStep(2)` direkt och hoppar över det anropet — ingen produktionsrisk, men framtida scripts bör kalla `eldKundflodeApplyFalt('0160')` först för representativa KUNDFLODE=1-bilder.

HEAD lokalt: `13819c63edfe099a102a0865787afdf8809212e2`
origin/main: `13819c63edfe099a102a0865787afdf8809212e2`
VPS: ej kontrollerad
