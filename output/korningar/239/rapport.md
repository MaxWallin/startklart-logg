# AVSLUTSRAPPORT Session 239 — Rivningens materialsteg: valrutor, zip-namn, PDF-overlapp

## NU — baslinje

Nyckelord: BASLINJE. Status: OK.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/239b_materialsteg_rattning.md
    4591 /Users/max/StartKlart/output/spec/239b_materialsteg_rattning.md

$ bash scripts/k.sh test -f output/ko/238/KLAR && echo FINNS
FINNS

$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD
711a15cd1334c88af67ac8907696832a797b64ba
$ bash scripts/k.sh git rev-parse origin/main
711a15cd1334c88af67ac8907696832a797b64ba

$ bash scripts/k.sh python3 scripts/baslinje.py --head 711a15cd1334c88af67ac8907696832a797b64ba
BASLINJE OK
```

Kartlaggning:
- Eldstadens valrutor ar `div.ruta-grid > button.seg-btn[data-value]` (CSS `static/css/main.css:319-325`) med `.active` → bla kant + bla fylld bakgrund. Anvands i `eld-atgard` (`static/index.html:476-479`), `eld-bygg-grid`, `eld-rum-seg`, `eld-vaning-seg` m.fl.
- Rivningens materialsteg (`static/js/rivning.js:300-328`) renderade i stallet webblasarens standardradioknappar (`<label><input type="radio" ...>`) med egen flex-stil, darav mobila forskjutningen i session 237:s skarmbilder.
- Zip-namnet kom fran `startklart/paths.py:proj_slug` som returnerade `'menja_6_'` nar enhet var tom (sista grenen `'%s_%s_%s' % (t, bl, '')`), vilket gav `rivning_menja_6_.zip`.
- PDF-overlappet: `startklart/generators/materialinventering.py:25` satte `_VET_EJ_TXT = 'Vet ej \u2014 kontrolleras f\u00f6re rivningsstart'` i Forekommer-kolumnen (bredd 30 mm vid x=72 mm), texten ~45 mm vid Helvetica 7pt → flot in i Var i byggnaden-kolumnen (x=102 mm).

## NV — rattning

Nyckelord: valruta. Status: OK.

Andringar:
- `static/js/rivning.js:rvMaterialInit` renderar nu `<div class="ruta-grid" id="mat-seg-{k}"><button class="seg-btn" data-value="Ja" ...>Ja</button>...</div>` — samma komponent och CSS som eldstaden, inga egna stilar. Dolda radioinputs behalls (`display:none`) sa 237:s Playwright-selektor `input[name="mat-X"][value="Nej"]` fortsatter fungera. Ny `rvMatSegKlick(btn)` satter radio + dispatchar `change`; `rvMatSvarChange(k)` uppdaterar seg-btn-aktiv-visning + ja-box. `rvSamlaInventering` laser ur radio (en kalla).
- `startklart/paths.py:proj_slug` fick `en in ('0', '')` → `'%s_%s' % (t, bl)` (samma monster som `full_beteckning` i session 237). Zip-namn blir `rivning_menja_6.zip` utan avslutande `_`.
- `startklart/generators/materialinventering.py:_rad_for_kategori` splittrar Vet ej: Forekommer visar `Vet ej`, Var i byggnaden visar `kontrolleras f\u00f6re rivningsstart`, Hantering `\u2013` — ingen cell overfloder.
- Cache-buster `?v=20261021b` → `?v=20261021d` for rivning.js.

Nya tester `tests/test_rivning_materialsteg_239.py` (7 st, 1 Playwright):

```
$ bash scripts/k.sh python3 -m pytest tests/test_rivning_materialsteg_239.py tests/test_rivning_materialsteg_237.py tests/test_beteckning_format.py tests/test_ascii.py -v 2>&1 | tail -30
tests/test_rivning_materialsteg_239.py::test_rivning_js_renderar_ruta_grid_och_seg_btn PASSED
tests/test_rivning_materialsteg_239.py::test_rivning_js_ingen_egen_valrutestil PASSED
tests/test_rivning_materialsteg_239.py::test_proj_slug_utan_enhet_slutar_inte_med_understreck PASSED
tests/test_rivning_materialsteg_239.py::test_zip_namn_slutar_inte_med_understreck PASSED
tests/test_rivning_materialsteg_239.py::test_pdf_innehaller_menja_6_utan_avslutande_kolon PASSED
tests/test_rivning_materialsteg_239.py::test_pdf_inga_textrutor_skar_varandra_horisontellt PASSED
tests/test_rivning_materialsteg_239.py::test_playwright_valruta_mobil_text_pa_samma_rad SKIPPED
tests/test_rivning_materialsteg_237.py::test_422_utan_svar_for_kategori PASSED
...
================== 27 passed, 3 skipped, 6 warnings in 2.52s ===================
```

## NW — kontroll i webblasaren

Nyckelord: skarmbild. Status: OK.

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh python3 output/korningar/239/kontroll_browser.py
Material desktop (MENJA): /Users/max/StartKlart/output/korningar/239/material_desktop.png
Material mobil (MENJA): /Users/max/StartKlart/output/korningar/239/material_mobil.png
Material desktop (MARGRETELUND): /Users/max/StartKlart/output/korningar/239/material_margretelund_desktop.png
Eldstad steg 2: /Users/max/StartKlart/output/korningar/239/eldstad_steg2_desktop.png

$ bash scripts/k.sh python3 output/korningar/239/pdf_och_zip.py
POST status: 200 file: rivning_menja_6_s239mi/materialinventering.pdf
ZIP status: 200 zip: rivning_menja_6_s239mi/rivning_menja_6.zip count: 3
files:
 - 1_Kontrollplan_rivning.pdf
 - 2_Rivningsplan.pdf
 - 3_Materialinventering.pdf
PNG: /Users/max/StartKlart/output/korningar/239/materialinventering_sida1.png 68147 bytes

$ bash scripts/k.sh bash scripts/server.sh stop
```

Beskrivning av bilderna:
- `material_desktop.png` (1280x900, 116 643 bytes, Danderyd MENJA 6): sex steg (prick 4 Material aktiv/gron), 10 kategorikort med `ruta-grid + seg-btn`. Asbest Ja (bla kant + bla bakgrund) → `VAR I BYGGNADEN: Eternitplattor pa fasad` + `HANTERING: Lamnas till godkand mottagare`. Bly Vet ej (bla aktiv). PCB/Kvicksilver/Koldmedier/freoner/Impregnerat tra/Tjarpapp/kreosot/Elektronik och ljuskallor/Oljetank/cistern/Ovrigt Nej (bla aktiv). ATERBRUK (VALFRITT): `Takpannor saljs`.
- `material_mobil.png` (390x844, 103 228 bytes): samma 10 rader; varje valruteklick radbryter 2+1 (Ja/Nej overst, Vet ej under) — text och markering ar hela knappen (ingen forskjutning).
- `material_margretelund_desktop.png` (116 660 bytes, Osteraker 0117 MARGRETELUND 13:4): identiskt mot MENJA.
- `eldstad_steg2_desktop.png` (154 922 bytes): eldstadens steg 2 (Uppgifter) — ATGARD-raden `Nyinstallation av eldstad / Vasentlig andring av befintlig eldstad` och FASTIGHETSTYP `Villa/smahus / Fritidshus / Flerbostadshus` visar samma seg-btn-mall; rivningens Ja/Nej/Vet ej ligger visuellt i samma familj.
- `materialinventering_sida1.png` (68 147 bytes): rubriken `Materialinventering`, `Fastighet: Danderyd Menja 6` (inget `:`), tabell med fyra kolumner. Asbest-raden `Ja | Eternitplattor pa fasad | Lamnas till godkand mottagare`; Bly-raden `Vet ej | kontrolleras fore rivningsstart | –` — inga cellofloden. Ovriga `Nej | – | –`.

Zip (anmalan 0162 MENJA 6): namn `rivning_menja_6.zip` (utan avslutande `_`), 3 medlemmar: `1_Kontrollplan_rivning.pdf`, `2_Rivningsplan.pdf`, `3_Materialinventering.pdf`.

## NX — avslut

Nyckelord: granska. Status: OK.

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh bash -c 'nohup python3 -m pytest tests/ -q > /tmp/svit_239.log 2>&1 & echo PID=$!'
PID=48030

$ bash scripts/k.sh tail -3 /tmp/svit_239.log
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2495 passed, 1 skipped, 59 warnings in 1904.25s (0:31:44)
<sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
```

Delta mot HEAD fran NU (session 238: 2488 passed): +7 nya tester (`test_rivning_materialsteg_239.py`). 0 fel.

```
$ bash scripts/k.sh wc -c STATUS.md
   18699 STATUS.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v 2>&1 | tail -8
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
============================== 5 passed in 0.09s ===============================

$ bash scripts/k.sh git commit -m "feat(session239): rattningar i materialsteget: valrutor, zip-namn och PDF-overlapp"
[main 83469cd] feat(session239): rattningar i materialsteget: valrutor, zip-namn och PDF-overlapp
 7 files changed, 226 insertions(+), 27 deletions(-)
 create mode 100644 tests/test_rivning_materialsteg_239.py

$ bash scripts/k.sh git push origin main
   711a15c..83469cd  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py | tail -1
Speglat 34 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad

$ bash scripts/k.sh python3 scripts/granska.py --session 239 --bas 711a15cd1334c88af67ac8907696832a797b64ba
SKREV /Users/max/StartKlart/output/granskning/239.md
```

**Fallna kommandon ur `output/granskning/239.md`:**

- 2026-10-21T15:20:07Z `python3 scripts/baslinje.py` (saknade `--head`, kordes om direkt med ratt flagga)
- 2026-10-21T15:25:45Z `pytest tests/test_rivning_materialsteg_239.py tests/test_rivning_materialsteg_237.py tests/test_beteckning_format.py tests/test_ascii.py -v` (`test_vet_ej_text_i_pdf` fol forst — min splittring av Vet ej gav `Kontrolleras` med stor K, test letar lowercase `kontrolleras`; andrade `_VET_EJ_VAR` till lowercase och koret pa 27 passed, 3 skipped)
- 2026-10-21T16:03:43Z `ps -p 48030 -o pid\,etime` (sviten fardig precis innan `ps`-anropet — PID-raden tom)
- 2026-10-21T16:06:48Z `pytest tests/test_docs_storlek.py -v` (STATUS.md var 20 535 byte efter sessionsrubriken; kortade ner 239-sektionen till 18 699 byte och koret pa 5 passed)

VPS: ej kontrollerad.

## HEAD lokalt / origin/main

```
HEAD lokalt : 83469cd79b9e26a684caa022149ab3607e4cce94
origin/main : 83469cd79b9e26a684caa022149ab3607e4cce94
VPS         : ej kontrollerad
```

## Forslag

1. **Delad valrutekomponent** (S, Claude): `static/js/eldstad.js` har flera eldByggValj/eldRumValj/eldVaningValj som alla upprepar samma seg-btn-aktiveringslogik. En gemensam `segBtnValj(gridId, value)` i `wizard.js` eller `common.js` skulle kortna varje forekomst med ~15 rader och gora framtida valrutor i andra floden (attefall, solceller, rivning) till en-radare. Nytta: minskar duplicering. Risk: liten — rent lokal refaktor.
2. **Material-radernas Ja/Nej/Vet ej som samlad komponent** (S, Claude): rivningens 10 materialrader renderar exakt samma HTML-mall varje gang. Lyft ut en `renderMaterialRad(k, namn)`-funktion i rivning.js — nyttjas aven om fler kategorier laggs till langre fram (t.ex. radon, isolering). Nytta: enklare utbyggnad. Risk: ingen.
3. **PDF-overlappsregression via automatiserat test** (S, Claude): `test_pdf_inga_textrutor_skar_varandra_horisontellt` i session 239 skulle kunna lyftas till en gemensam `tests/_pdf_overlap.py`-hjalpare och koras pa alla rivnings- och eldstadspdf:er. Nytta: tidig varning nar en ny generator-rad adderas som overfloder en cell. Risk: ingen.
