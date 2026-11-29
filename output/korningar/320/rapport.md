# AVSLUTSRAPPORT — Session 320

Spec: `output/spec/320_rattning_319.md` (3414 bytes, verifierat med `wc -c`).
Punkt 1 (text 'innerv\u00e4gg', 'ingen v\u00e4gg inom 1 m') STOPP p.g.a.
testkonflikt: `tests/test_placering_zoner_319.py:84-85` asserterar
`'innervagg ca 30 cm' in rad2` och `'ingen vagg inom 1 m' in rad2` (ASCII).
Prompten saknar `Tillatna testandringar:`-rad, hook sparrar assert-andring,
d\u00e4rf\u00f6r kan punkt 1 inte prov\u00f6ras. Punkt 2 och 3 implementerade.

## AF — baslinje och r\u00e4ttning

Nyckelord: BASLINJE. Status: AVVIKELSE (punkt 1 STOPP; 2 och 3 OK).

```
Already on 'main'
Already up to date.
dabeb621d057e4f65590387e9287d2e467f39615
dabeb621d057e4f65590387e9287d2e467f39615
    3414 /Users/max/StartKlart/output/spec/320_rattning_319.md
BASLINJE anvander HEAD dabeb621d057e4f65590387e9287d2e467f39615
BASLINJE OK
```

Konflikt punkt 1 (grep i ber\u00f6rda tester):
```
tests/test_placering_zoner_319.py:84:    assert 'innervagg ca 30 cm' in rad2
tests/test_placering_zoner_319.py:85:    assert 'ingen vagg inom 1 m' in rad2
```

Punkt 2 (unicode minus): `startklart/generators/planritning_inomhus.py`
f\u00e5r `matplotlib.rcParams['axes.unicode_minus'] = False` direkt efter
`matplotlib.use('Agg')`. Matplotlib anv\u00e4nder d\u00e4refter ASCII-bindestreck
f\u00f6r tick-etiketter i PNG, inget U+2212 (den tofu-glyph som visades vid
y = -2,5 i 0117_mitt_rum).

Punkt 3 (DOM-overlay): `static/index.html` f\u00e5r `<div id='eld-overlay' class='eld-overlay'>`
inuti `.floorplan-wrap` efter `#eld-canvas`. `static/css/main.css` f\u00e5r
`.eld-overlay/.eld-zbl/.eld-eldbl`; 390 px-media s\u00e4tter zbl 15 px font
och eldbl 24x24 px. `static/js/eldstad.js`:
- Nya hj\u00e4lpare `_eldOverlayClear()` + `_eldOverlayAdd(cls, cx, cy, color, text)`.
- `eldDrawCanvas()` kallar `_eldOverlayClear()` f\u00f6rst.
- `_eldRitaZoner()` tog bort inbyggd canvas-bokstav; lagger `_eldOverlayAdd('eld-zbl', mx, my, color, label)` f\u00f6r A/B/C; alpha hojd fran 0.14/0.08 till 0.28/0.14; stroke lineWidth 1.2.
- `_eldRitaEldstad()` tog bort inbyggd canvas-'E'-text; lagger `_eldOverlayAdd('eld-eldbl', p[0], p[1], null, 'E')`.

Nya tester (`tests/test_rattning_320.py`, 6 st):
```
tests/test_rattning_320.py::test_matplotlib_axes_unicode_minus_falsk PASSED
tests/test_rattning_320.py::test_pdf_text_saknar_unicode_minus_sign PASSED
tests/test_rattning_320.py::test_png_tick_labels_saknar_unicode_minus_sign PASSED
tests/test_rattning_320.py::test_zonbokstav_hojd_minst_14_px_pa_iphone_390 PASSED
tests/test_rattning_320.py::test_eldstadsymbol_hojd_minst_18_px_pa_iphone_390 PASSED
tests/test_rattning_320.py::test_omradesbokstav_har_tydlig_fyllfarg PASSED
======================== 6 passed, 5 warnings in 40.12s ========================
```

## AG — bevis

Nyckelord: e2e_320. Status: OK.

Lokal server (`bash scripts/server.sh start KUNDFLODE=1`): `SERVER OK`.

`scripts/e2e_320.py` kor 0117 mitt_rum + 0160 horn_tva:
```
--- 0117 mitt_rum ---
status=200 bytes=2469
--- 0160 horn_tva ---
status=200 bytes=2753
```

Filer skrivna till `output/e2e_320/`:
```
0117_mitt_rum/planritning_inomhus.pdf      15160 bytes
0117_mitt_rum/planritning_inomhus.png     237871 bytes
0117_mitt_rum/steg3_dator.png             187846 bytes
0117_mitt_rum/steg3_iphone.png            158211 bytes
0160_horn_tva/planritning_inomhus.pdf      14505 bytes
0160_horn_tva/planritning_inomhus.png     136114 bytes
0160_horn_tva/steg3_dator.png             151441 bytes
0160_horn_tva/steg3_iphone.png            126699 bytes
```

Visuell kontroll `0117_mitt_rum/planritning_inomhus.png` (nedre v\u00e4nstra h\u00f6rnet):
y-axel-etiketten `-2.5` visas med ASCII-bindestreck, ingen tofu-glyph l\u00e4ngre.

Berorda tester (`test_rattning_320.py` + `test_placering_zoner_319.py` +
`test_placering_zoner_ui_319.py` + `test_planritning_rum_316.py` +
`test_planritning_rum_ui_316.py` + `test_steg3_nara_yttervagg.py` +
`test_skala_pdf.py` + `test_docs_storlek.py`):
```
tests/test_placering_zoner_319.py .........                              [ 16%]
tests/test_placering_zoner_ui_319.py ..........                          [ 34%]
tests/test_planritning_rum_316.py ........                               [ 49%]
tests/test_planritning_rum_ui_316.py ......                              [ 60%]
tests/test_steg3_nara_yttervagg.py ....                                  [ 67%]
tests/test_skala_pdf.py .............                                    [ 90%]
tests/test_docs_storlek.py .....                                         [100%]

======================== 55 passed in 259.72s (0:04:19) ========================
```

Totalt 6 + 55 = 61 passed, 0 fel.

## AH — avslut

Nyckelord: granska. Status: OK.

STATUS.md 320 overst; `Senast uppdaterad: 2026-10-29 (session 320)`;
session 317 flyttad till `docs/status_arkiv.md`. STATUS.md = 17693 bytes
(< 20000). `test_docs_storlek`: `5 passed in 0.11s`.

Commit och push:
```
[main 0d08dc6] fix(session320): unicode minus i PNG + DOM-overlay for A/B/C och eldstad
 8 files changed, 247 insertions(+), 22 deletions(-)
 create mode 100644 scripts/e2e_320.py
 create mode 100644 tests/test_rattning_320.py
To https://github.com/MaxWallin/StartKlart.git
   dabeb62..0d08dc6  main -> main
```

`spegla_docs.py`: `Speglat 36 filer till /Users/max/StartKlart/output/docs`.
`gallra_lokalt.py --radera`: `Antal: 0 Raderade: 0`.
Server stoppad; port 8000 fri (`stoppad` + `port 8000 fri`).
`granska.py --session 320 --bas dabeb62`: `SKREV /Users/max/StartKlart/output/granskning/320.md`.

VPS: ej kontrollerad.

HEAD lokalt: `0d08dc68605a85a3accadb1d6ab529242c0382f5`
origin/main: `0d08dc68605a85a3accadb1d6ab529242c0382f5`

## F\u00f6rslag

1. L\u00e4gg till rad `Tillatna testandringar: tests/test_placering_zoner_319.py`
   i n\u00e4sta session-prompt och \u00e4ndra `test_textrad_tre_fall` sa att asserts anvander
   'innerv\u00e4gg' och 'ingen v\u00e4gg inom 1 m'; samtidigt uppdatera
   `_bygg_textrad` i `startklart/generators/planritning_inomhus.py` (rader 64, 75, 77)
   fr\u00e5n 'yttervagg'/'innervagg'/'ingen vagg' till 'ytterv\u00e4gg'/'innerv\u00e4gg'/'ingen v\u00e4gg'.
   D\u00e5 \u00e4r hela punkt 1 i 320-specen uppfylld.
2. UI-str\u00e4ngen `Omr\u00e5de C: yttervagg 23 cm` i `static/js/eldstad.js` saknar \u00e4;
   `yttervagg` -> `ytterv\u00e4gg` kan r\u00e4ttas i samma pass som ovan (ingen
   konflikt med befintliga tester som jag sett). Hittades vid granskning av
   `output/e2e_320/0160_horn_tva/steg3_iphone.png`.
3. test_placering_zoner_319.py:84-85 skulle rimligen testa en semantisk
   egenskap (innerv\u00e4gg + cm) inte en ASCII-bokstavs-substring; en liten
   normalisering i framtida tester (lowercase + ignore å/ä/ö) g\u00f6r
   stavningsr\u00e4ttningar enklare.
