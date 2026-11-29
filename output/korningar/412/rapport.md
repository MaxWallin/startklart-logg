# AVSLUTSRAPPORT — Session 412

Beteckningar enligt rapportrad: MD, ME, MF, MG.

## MD — baslinje

Status: OK

`output/ko/411/KLAR` finns. `git switch main`, `git pull --ff-only`, HEAD = origin/main.

```
$ ls /Users/max/StartKlart/output/ko/411/KLAR
-rw-r--r--  1 max  staff  149 Nov  5 23:01 /Users/max/StartKlart/output/ko/411/KLAR

$ git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.

$ git pull --ff-only
Already up to date.

$ git rev-parse HEAD
619bba18499eb6a398e549180678dfa9dbc7555e

$ git rev-parse origin/main
619bba18499eb6a398e549180678dfa9dbc7555e
```

BASLINJE.

## ME — mätning (före)

Status: OK

`output/e2e_412/mat_skala.py` (PyMuPDF `get_drawings` + rect-bbox + `get_text`). Lahall 12,4 × 8,7 m vid angiven skala:

| ritning | angiven skala | verklig längd | förväntat mm | uppmätt mm | fel | rätt (±1 %)? |
|---|---|---|---|---|---|---|
| planritning_inomhus | 1:100 | 12,4 m | 124,0 | 40,6 (hor), 39,0 (ver) | 67,3 % | nej |
| situationsplan | 1:400 | 12,4 m | 31,0 | 31,3 | 1,1 % | nej (marginellt) |
| planskiss (i fasadritning) | 1:200 | 12,4 m | 62,0 | 62,0 | 0,0 % | ja |
| takplansritning | 1:100 (text) | — | N/A (PNG, `bbox_inches='tight'`) | — | — | ej mätbar |
| rivningsplan | — | — | ReportLab-textdokument | — | — | N/A |

```
$ python3 output/e2e_412/mat_skala.py
{
  "planritning_inomhus": {
    "papper_mm": [297.0, 210.0],
    "angiven_skala_text": [100],
    "verklig_langd_m": 12.4,
    "verklig_bredd_m": 8.7,
    "forvantad_langd_mm_1_100": 124.0,
    "forvantad_bredd_mm_1_100": 87.0,
    "storsta_hor_mm": [40.6, 40.6, 36.2],
    "storsta_ver_mm": [39.0, 39.0, 11.2],
    "fel_hor_procent": 67.3,
    "ratt_1_procent": false
  },
  "situationsplan": {
    "papper_mm": [297.0, 210.0],
    "papperstorlek_api": "A4",
    "skala_api": 400,
    "forvantad_langd_mm": 31.0,
    "forvantad_bredd_mm": 21.75,
    "kandidat_bygg_langsida_mm": 31.34,
    "fel_procent": 1.1,
    "ratt_1_procent": false
  },
  "planskiss_i_fasadritning": {
    "angiven_skala": "1:200",
    "forvantad_langd_mm": 62.0,
    "planskiss_langsida_mm": 62.0,
    "fel_procent": 0.0,
    "ratt_1_procent": true
  },
  "takplansritning": {
    "kommentar": "generate_takplansritning anvander bbox_inches=tight och ingen pap-mm layout. Angiven skala text \"1:100\" men den bygger inte axes efter mm — matning ej meningsfull som absolut skala.",
    "angiven_skala_text": "1:100",
    "ratt_1_procent": null
  },
  "rivningsplan": {
    "kommentar": "generate_rivningsplan ar ReportLab-text (ingen ritning).",
    "angiven_skala": "N/A",
    "ratt_1_procent": null
  }
}
```

Inga tester läser den felaktiga planritningsskalan — fortsätter.

## MF — rättning och tester

Status: OK

`startklart/generators/planritning_inomhus.py` — nya konstanter `_MARG_SIDE_MM=6.0`, `_MARG_TOP_MM=13.0`, `_MARG_BOT_MM=7.0`, `_XLIM_FAKTOR=1.2`, `_YLIM_FAKTOR=1.36`. `_choose_paper_planritning` ändrad till `disp_w_mm = 1.2·bw·1000/s` + `disp_h_mm = 1.36·bh·1000/s` matchat mot usable_area = papper minus margins. `generate_planritning_inomhus_pdf` sätter axes med `fig.add_axes([x_mm/w_mm, y_mm/h_mm, axes_w_mm/w_mm, axes_h_mm/h_mm])` där `axes_w_mm = 1200·bw/s` och `axes_h_mm = 1360·bh/s`.

`startklart/generators/situationsplan.py` — nya konstanter `_SITU_TOP_MM=15.0`. `_choose_scale_paper_situ` justerar usable = min(w_mm, h_mm - _SITU_TOP_MM). `generate_situationsplan_pdf` sätter axes `[0, 0, 1.0, (h_mm-top)/h_mm]` så box-aspect = data-aspect = 1:scale.

Efter rättning (PyMuPDF rect-bbox-mätning):

```
$ python3 output/e2e_412/mat_skala.py  # (efter uppdaterad bbox-matning)
"planritning_inomhus":
  "hus_bbox_mm": [124.0, 87.0, [86.5, 59.5]],
  "fel_bbox_procent": 0.0,
  "ratt_1_procent": true
"situationsplan":
  "bygg_bbox_mm": [31.0, 21.75, [133.0, 101.6]],
  "fel_procent": 0.0,
  "ratt_1_procent": true
"planskiss_i_fasadritning":
  "fel_procent": 0.0,
  "ratt_1_procent": true
```

Takplansritning rapporteras som skalfri PNG (bygger inte axes efter mm). Rivningsplan rapporteras som ReportLab-textdokument.

Ny `tests/test_skala_ovriga_412.py` (6 tester): planritning 12,4×8,7 m @1:100 A4 + bbox-match + text-inom-papperet; planritning 25×20 m @1:100 → A3 + bbox-match; situationsplan 12,4×8,7 m @1:400 A4 + text-inom-papperet; planskiss 1:200 via `meta`; takplansritning PNG-kontrakt; rivningsplan utan "skala 1:" i text.

Server uppe (standardmiljö), riktad körning — 72 filer som rör de fyra generatorerna + 409/411/docs_storlek/412:

```
$ python3 -m pytest $(grep -l "planritning_inomhus\|situationsplan\|takplansritning\|rivningsplan" tests/*.py) tests/test_skala_ritningar_409.py tests/test_rattning_411.py tests/test_docs_storlek.py tests/test_skala_ovriga_412.py -q
...
788 passed, 4 skipped, 6 warnings in 829.03s (0:13:49)
```

Nya tester separat:

```
$ python3 -m pytest tests/test_skala_ovriga_412.py -v
tests/test_skala_ovriga_412.py::test_planritning_inomhus_skala_1_100_12x8 PASSED
tests/test_skala_ovriga_412.py::test_planritning_inomhus_skala_1_100_stor_a3 PASSED
tests/test_skala_ovriga_412.py::test_situationsplan_skala_1_400_12x8 PASSED
tests/test_skala_ovriga_412.py::test_planskiss_i_fasadritning_1_200 PASSED
tests/test_skala_ovriga_412.py::test_takplansritning_skalfri_png PASSED
tests/test_skala_ovriga_412.py::test_rivningsplan_text_ingen_skala PASSED
======================== 6 passed, 5 warnings in 2.38s =========================
```

0 failed, 0 skipped (av dessa 6 nya + sviten 788 passed / 4 skipped).

## MG — fasadstegets bild, bilder och avslut

Status: OK

`output/e2e_412/bild_fasadsteg.py` kör Playwright chrome 1440×900 mot localhost:8000 med `KUNDFLODE=1`. Flöde: fyll LAHÄLL 12:9 → steg 1 (byggnad väljs via `_bkSelect`), steg 2 (Contura+i10+rökrör-diameter 150+bärande betongplatta+förbränningsluft rumsluft+montörsfirma), steg 3 (`eldPlacement` sätts programmatiskt till mitt resp nocklinje), steg 4 (`eldp4f.active`, väntar på `eld-fv-img` med `data:image/png`).

```
$ python3 output/e2e_412/bild_fasadsteg.py
== Fasadsteg: placering mitt ==
  valt varumarke: Contura
  vald modell: i10
  eldValideraSteg2 = True
  eldGoToPlacering aktiv -> True
  skrev output/e2e_412/steg4_mitt_full.png
  skrev output/e2e_412/steg4_mitt_panel.png
  rader: {'skorsten_rad': 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,0 m över taktäckningen (fall 1).', 'vagghojd_rad': 'Vägghöjd 2,7 m (standard)', 'taklutning_rad': 'Taklutning 27° (standard)', 'nockhojd_rad': 'Nockhöjd 4,9 m (beräknad)'}
== Fasadsteg: placering pa nocklinjen ==
  valt varumarke: Contura
  vald modell: i10
  eldValideraSteg2 = True
  eldGoToPlacering aktiv -> True
  skrev output/e2e_412/steg4_nocklinje_full.png
  skrev output/e2e_412/steg4_nocklinje_panel.png
  rader: {'skorsten_rad': 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,2 m över taktäckningen (fall 1).', 'vagghojd_rad': 'Vägghöjd 2,7 m (standard)', 'taklutning_rad': 'Taklutning 27° (standard)', 'nockhojd_rad': 'Nockhöjd 4,9 m (beräknad)'}
```

Bilder efter rättning:

```
$ ls -la /Users/max/StartKlart/output/e2e_412/*.png
-rw-r--r--  1 max  staff  170333  fasadritning_med_planskiss_efter.png
-rw-r--r--  1 max  staff   40886  planritning_efter.png
-rw-r--r--  1 max  staff   24610  situationsplan_efter.png
-rw-r--r--  1 max  staff  137148  steg4_mitt_full.png
-rw-r--r--  1 max  staff   90780  steg4_mitt_panel.png
-rw-r--r--  1 max  staff  136336  steg4_nocklinje_full.png
-rw-r--r--  1 max  staff   90026  steg4_nocklinje_panel.png
```

Alla PNG lästes via Read:
- `planritning_efter.png`: hus-rektangel 1:100 (12,4×8,7 m) med eldstad i mitten, brandavståndscirkel 500 mm (streckad röd), rökkanal-pil mot skorsten, pilar 3,8 m mot båda gavelkanterna, Ytterväggens insida som streckad linje 0,3 m innanför. Rubrik 'Planritning – Eldstad (skala 1:100) LAHALL 12:9', 'Skala 1:100 (A4)' längst ner till vänster.
- `situationsplan_efter.png`: röd fastighetsgräns (40×40 m fyrkant), grå byggnad 12,4×8,7 m centralt placerad, rubrik 'Situationsplan – Eldstad/Rökkanal – LAHALL 12:9', 'Skala 1:400 (A4)'.
- `fasadritning_med_planskiss_efter.png`: 'Fasad mot söder (långsida) (A)' med skorsten, mått 12,4 m under; 'Fasad mot öster (gavel) (B)' med sadeltak, mått 8,7 m under; båda med Nock 4,92 m, Vägg 2,75 m, 'Skorsten över nock 0,35 m'. Skorsten-textblock längst ner till vänster med 'Krav enligt NVI 3000 (fall 1): minst 1,0 m över taktäckningen, minst 0,4 m över nock', 'Skorstenen sneddras 0,35 m (A-punkt) för att inte gå genom nocken', 'Avstånd cc skorsten–nock 0,35 m'. Skalstock 'Skala 1:100 (0-5 m)'. Planskiss 1:200 centrerad med N-pil och A/B-pilar. Titelruta 'Fasadritning / Täby kommun / LAHALL 12:9 / Skala 1:100 (A3)'.
- `steg4_mitt_full.png`: Steg 4 Fasad aktiv i stegmätaren. Vänster kolumn FASADRITNING med takform Sadeltak, Vägghöjd 2,7 m (standard), Taklutning 27° (standard), Nockhöjd 4,9 m (beräknad), NVI-raden 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,0 m över taktäckningen (fall 1).'. Höger kolumn FÖRHANDSVISNING med fasadritning (A, B + skalstock + planskiss + Skorsten-textblock med NVI, A-punkt, cc). Grön ruta 'Skorstenen står där du placerade eldstaden. Vardagsrum, bottenvåning'.
- `steg4_mitt_panel.png`: samma som ovan beskuret till `#eldp4f`.
- `steg4_nocklinje_full.png`: samma struktur som mitt, men NVI-raden visar 1,2 m över taktäckningen (fall 1). Planskissen i preview visar eldstad på nocklinjen (markör skild från centrum).
- `steg4_nocklinje_panel.png`: beskuret till panelen.

Ingen fejkad bild — flödet gick igenom på riktigt via Playwright.

STATUS.md: Session 412 överst, 'Senast uppdaterad: 2026-11-06 (session 412)', Session 409 flyttad till `docs/status_arkiv.md` (STATUS.md 19 785 bytes < 20 000).

Commit + push:

```
$ git add startklart/generators/planritning_inomhus.py startklart/generators/situationsplan.py tests/test_skala_ovriga_412.py STATUS.md docs/status_arkiv.md
$ git commit -m "412: skala 1:100/1:400 ..."
 5 files changed, 263 insertions(+), 20 deletions(-)
 create mode 100644 tests/test_skala_ovriga_412.py
$ git push origin main
   619bba1..603c2df  main -> main
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/server.sh stop
$ bash scripts/server.sh status
stoppad
$ python3 scripts/granska.py --session 412 --bas 619bba18499eb6a398e549180678dfa9dbc7555e
SKREV /Users/max/StartKlart/output/granskning/412.md
```

VPS: ej kontrollerad.

## HEAD

HEAD lokalt: `603c2dffc019bf60e2d57aa9644850f1bdeddf94`
origin/main: `603c2dffc019bf60e2d57aa9644850f1bdeddf94`
VPS: ej kontrollerad.

## Förslag

1. **Gör takplansritning skalenlig som PDF** — idag returnerar `generate_takplansritning` endast PNG med `bbox_inches='tight'` och titel 'skala 1:100' som inte kan verifieras. Nytt `generate_takplansritning_pdf` som använder samma mm-baserade add_axes-mönster som planritning_inomhus skulle göra solcellsflödet skalenligt. Nytta: handling kan skrivas ut i exakt 1:100. Risk: liten, ändrar bara solcellsrouten.
2. **Spegla `_SITU_TOP_MM` / `_SITU_BOT_MM`** i situationsplan — idag reserveras bara 15 mm överst för titeln. Om kommuner senare lägger till krav på marginal för plan-nord-pil eller skalstock kan det behövas en bottenmarginal. Nytta: proaktiv headroom. Risk: minimal.
3. **Centralisera paper/axes-helpers** — tre generatorer (fasadritning, planritning_inomhus, situationsplan) duplicerar logik för 'välj papper + placera add_axes så aspect='equal' inte krymper boxen'. En gemensam helper i `startklart/generators/_skala.py` skulle göra framtida rättningar enklare. Nytta: mindre risk att samma bugg uppstår igen. Risk: måttlig refaktorering.
