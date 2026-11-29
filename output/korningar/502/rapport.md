# AVSLUTSRAPPORT Session 502 — NVI-DoP ur visaren (dry-run)

Spec: output/spec/502_nvi_dop_ur_visaren.md (2838 bytes, bekraftad via `wc -c`).
Bas: HEAD vid start lokalt = origin/main = `b942eebf868fdc6b787a3e838d32df6bc4218aa1`.

## ZP — hamtning och utlasning

Status: OK

Hamtning av `/page/ladda_ner`, bekraftelse av 4 visarlankar, Playwright headless
Chrome mot varje indd.adobe.com-visare, skarmbilder + DOM-text + tesseract-OCR
(swe) per sida. Alla fyra DoP ar 1 sida i visaren; sida_2..sida_4 blev
identiska kopior (ArrowRight navigerade inte — visaren tog inte emot
tangenttryck). Ingen av visarna exponerade `a[href*='.pdf']` eller
nedladdningsknapp, saa ingen PDF kunde sparas.

```
ladda_ner.html hamtad: 39277 bytes, sha256=0879d84ed083332a7ab23d406e6dabe232736a80f246ca95b1e166724ce7c792
Alla 4 visarlankar finns i ladda_ner.html.

=== nvi2000_t450: NVI 2000 T450 ===
  pdf-lankar i DOM: []
  sida 1..4: nvi2000_t450_sida_N.png (319410 bytes, sha256=88a2d8eda13acc8d...)

=== nvi2000_t450_combi: NVI 2000 T450 Combi ===
  pdf-lankar i DOM: []
  sida 1..4: nvi2000_t450_combi_sida_N.png (324566 bytes, sha256=faaa40b9a80b9786...)

=== nvi2000_t600: NVI 2000 T600 ===
  pdf-lankar i DOM: []
  sida 1..4: nvi2000_t600_sida_N.png (315641 bytes, sha256=417f2be47f937dc5...)

=== bastu3000: Bastu 3000 ===
  pdf-lankar i DOM: []
  sida 1..4: bastu3000_sida_N.png (345529 bytes, sha256=194c9760dd03c1b2...)

manifest.csv: 16 rader
```

Utlasta varden per DoP (textutdrag ur sida_1.ocr.txt):

```
NVI 2000 T450  (indd .../view/f7b1bd17-447d-4ea5-a31b-86428c0e6bc4)
  PRESTANDADEKLARATION T450
  Nr: DOPSE-T450-CPR-265403
  Produkttypens identifikationskod: Flervaggig systemskorsten av metall,
    modell NVI2000: T450 - N1 - D - Vm - L50100 - G50
  Harmoniserad standard: EN 1856-1:2009
  Tryckhallfasthet: Max skorstenslangd: 20m. Brandmotstand: T450-G50.
  Nalden den 25 maj 2021
  -> produktbeteckning=T450-N1-D-Vm-L50100-G50, G50, L50100, max 20 m
  innerdiameter: saknas i DoP:en

NVI 2000 T450 Combi  (indd .../view/2715574a-d5ad-4ac2-8853-4d1fa3d4e89a)
  PRESTANDADEKLARATION NVI 2000 COMBI
  Nr: DOPSE-T450-CPR-265403   <-- SAMMA DoP-nr som NVI 2000 T450 (flagga)
  Produkttypens identifikationskod: Flervaggig systemskorsten av metall,
    modell NVI 2000 COMBI: T450 - N1 - D/W - V2 - L50100 - G50
  Harmoniserad standard: EN 1856-1:2009
  Max skorstenslangd: 20m. Brandmotstand: T450-G50.
  Nalden den 1 mars 2018
  -> produktbeteckning=T450-N1-D/W-V2-L50100-G50, G50, L50100, max 20 m
  innerdiameter: saknas i DoP:en

NVI 2000 T600  (indd .../view/dc72d79d-f4a0-41f1-8a2a-848749b50ee9)
  PRESTANDADEKLARATION T600
  (DoP-nr saknas i rubriken — bara Rapportnummer 0402-CPR-265403, 2004-06-21)
  Typ enligt standard: NVI 2000: SS EN 1856-1:2009 T600-N1-D-Vm-L50100-G50
  Harmoniserad standard: EN 1856-1:2009
  Tryckhallfasthet: Max skorstenslangd: 20m. Brandmotstand: T600-G50.
  Nalden den 1 mars 2018
  -> produktbeteckning=T600-N1-D-Vm-L50100-G50, G50, L50100, max 20 m
  innerdiameter: saknas i DoP:en

Bastu 3000  (indd .../view/e11b7e9e-15dc-4576-97e2-268e3d950d4f)
  PRESTANDADEKLARATION T600
  (DoP-rubriken anger NVI 3000; saljs som Bastu 3000 pa nvi.se — flagga)
  (DoP-nr saknas i rubriken — bara Rapportnummer 0402-CPR-265403, 2004-06-21)
  Typ enligt standard: NVI 3000: SS EN 1856-1:2009 T600-N1-D-Vm-L50080-G75
  Harmoniserad standard: EN 1856-1:2009
  Tryckhallfasthet: Max skorstenslangd: 10m. Brandmotstand: T600-G75.
  Nalden den 30 mars 2026
  -> produktbeteckning=T600-N1-D-Vm-L50080-G75, G75, L50080, max 10 m
  innerdiameter: saknas i DoP:en
```

manifest.csv finns under `output/dop/nvi/visare/manifest.csv` (16 rader).

Nyckelord `produktbeteckning`: OK (star i tabellen och i textutdragen).

## ZQ — dry-run, avslut

Status: OK

`output/dop/dryrun_502.md` + `.csv` skrivna i 489:s format. 4 rader
`ny (kandidat)`, 0 oforandrade, 0 konflikter, 0 verifierade. Alla fyra blir
`kandidat` eftersom innerdiameter inte star i nagon av DoP:erna (och
RISE-dokument raknas inte som kalla enligt spec). `rokror_diameter_mm=okand`
flaggat i tabellen.

```
SELECT varumarke, modell, status FROM produkt
 WHERE varumarke='NVI'
   AND modell IN ('NVI 2000 T450','NVI 2000 T450 Combi',
                  'NVI 2000 T600','Bastu 3000')
 ORDER BY modell;
 -> 0 rader (foreslagna modeller finns inte idag)

SELECT varumarke, modell, status FROM produkt
 WHERE varumarke='NVI' ORDER BY modell;
 -> NVI | NVI 3000 T450       | verifierad
    NVI | NVI 3000 T450 Combi | verifierad
```

Ingen skrivning till Neon. Ingen upload till R2. STATUS.md 502 overst,
499 flyttad till `docs/status_arkiv.md`:

```
   19075 /Users/max/StartKlart/STATUS.md   (under 20000)
    8607 /Users/max/StartKlart/CLAUDE.md
tests/test_docs_storlek.py: 5 passed in 0.12s
```

Commit + push klara:

```
[main 9a40e7e] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 216 insertions(+), 8 deletions(-)
 create mode 100644 scripts/data/hamta_nvi_visare_502.py
To https://github.com/MaxWallin/StartKlart.git
   b942eeb..9a40e7e  main -> main

spegla_docs.py: Speglat 37 filer till /Users/max/StartKlart/output/docs
granska.py --session 502 --bas b942eeb...: SKREV output/granskning/502.md
```

Nyckelord `granska`: OK.

## Forslag

1. Be NVI om PDF-filer for de fyra DoP:erna (visaren exponerar ingen direkt
   nedladdning; nuvarande kalla ar skarmbild + OCR vilket introducerar
   OCR-fel som `L50080` vs `L50100`; L-koden ar visuellt bekraftad men inte
   100% sakert fri fran andra OCR-artefakter).
2. Flagga till NVI att NVI 2000 T450 och NVI 2000 T450 Combi delar
   DoP-nummer `DOPSE-T450-CPR-265403` — samma som flaggades for NVI 3000
   T450/Combi i session 486.
3. Bekrafta hur `Bastu 3000` ska lagras: som egen modell (Max-namn) eller
   som alias/variant av NVI 3000 T600 (DoP-rubrik). Innan status hoppar
   fran `kandidat` till `verifierad` behovs ocksa innerdiameter.
4. For att 4 pendlande kopior per DoP i `visare/` ska undvikas i framtiden:
   lagg till `page.locator('.indd-canvas').focus()` fore ArrowRight, eller
   anvand visarens `?page=N`-parameter om API:t stodjer det (ej verifierat).

## HEAD lokalt / origin / VPS

```
HEAD lokalt           = 9a40e7e191d2c0f0adf06e4e530c196c18e00cef
origin/main           = 9a40e7e191d2c0f0adf06e4e530c196c18e00cef
VPS                   = ej kontrollerad (ingen deploy; produktion kvarstar pa 1005343)
```
