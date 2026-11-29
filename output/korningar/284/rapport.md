# AVSLUTSRAPPORT Session 284

## UX — baslinje

HEAD lokalt = origin/main = `5cf1443`:
```
5cf144360a92b58cb27a2f0e804fe1959c81994e
```

`baslinje.py`:
```
BASLINJE anvander HEAD 5cf144360a92b58cb27a2f0e804fe1959c81994e
BASLINJE OK
```

Grep: ledtexten (`#eld-rok-hint`) och rubriken `Rokrordiameter (mm)` i `static/`:
```
static/index.html:547:            <div id='eld-rok-hint' style='display:none;font-size:12px;color:#6b7280;margin-bottom:8px;'></div>
static/index.html:602:          <label>Rokrordiameter (mm) ...
static/js/eldstad.js:2104:    var txt = 'Anvisningen anger anslutningsalternativ: ...';
static/js/eldstad.js:2108:    hint.textContent = 'Anvisningen anger ...utvandigt ... installationsanvisningen.';
```

Sektioner i planritningssteget (eldp3) FORE — ordning uppifran: rum (`#eld-rum-seg` rad 913), vaning (`#eld-van-block` rad 923), markera placering + byggval (`#eld-cv-bldg-row` rad 938), canvas (rad 944).

FORE-bilder (KUNDFLODE=1, 0162/Contura/i20 for att hinten syns):
```
output/korningar/284/fore_rokror_dator.png
output/korningar/284/fore_rokror_iphone.png
output/korningar/284/fore_steg3_dator.png
output/korningar/284/fore_steg3_iphone.png
```

Nyckelord: BASLINJE. Status: OK.

## UY — ledtexten under rubriken

Flyttade `<div id='eld-rok-hint'>` fran modell-sektionen (efter `#eld-alias-hint`) till inne i `#eld-rokror-wrap`, direkt efter `<label>Rokrordiameter (mm) ...</label>` och fore `#eld-rokror-forifylld`. Marginal: `margin-top:4px;margin-bottom:8px;`.

Verifikation (grep efter flytten):
```
601:          <label>Rokrordiameter (mm) * ...
602:          <div id='eld-rok-hint' style='display:none;font-size:12px;color:#6b7280;margin-top:4px;margin-bottom:8px;'></div>
```

JS i `eldstad.js` orort — `document.getElementById('eld-rok-hint')` fungerar oavsett parent. Texten (ledtexten) andras inte.

Nyckelord: ledtext. Status: OK.

## UZ — ny ordning i planritningssteget

Omordnade sektionerna i `#eldp3` sa att ordningen uppifran ar: byggval (`#eld-cv-bldg-row` innehaller rubrik + `#eld-byggval`), vaning (`#eld-van-block`), rum (`#eld-rum-seg`), planritning (`section-label 'Markera placering'` + `<p>Klicka inuti...</p>` + `#eld-canvas` + hints).

Verifikation (grep i `index.html` efter omorderingen):
```
911:      <div id='eld-cv-bldg-row' class='hidden' style='margin-bottom:14px'>
916:      <div id='eld-van-block' class='hidden' style='margin-bottom:12px;'>
929:      <div class='field' style='margin-bottom:12px;'>  (eld-rum-seg radad under)
941:      <div class='section-label'>Markera placering</div>
944:        <canvas id='eld-canvas' width='560' height='400'></canvas>
```

Beroende behallet: `eldGoToPlacering` initierar `#eld-cv-bldg` och renderar `#eld-byggval` innan `eldInitCanvas(idx)` kors. Vid flera byggnader triggar byggvalRender-callback `eldInitCanvas(valIdx)`. Eftersom byggval nu ligger ovanfor canvas motsvarar DOM-ordningen det logiska beroendet uppifran-ned. `eld-van-block` visas/doljs oforandrat via `eldUpdateVaningar` (`antal_van !== '1'`), ingen koppling till byggval.

Playwright y-positioner (fran nya tester, viewport 1280x900 KUNDFLODE=1): `byggval=103 vaning=165 rum=241 canvas=379` (byggval < vaning < rum < canvas, OK). Pa iPhone 390x844 KUNDFLODE=1 motsvarande ordning, se tester nedan.

Kontrollerat pa iPhone 390x844 i screenshotskript och i Playwright-tester nedan.

Nyckelord: ordning. Status: OK.

## VA — avslut

Ny testfil `tests/test_ordning_steg3_284.py` (10 tester) — alla PASSED:
```
tests/test_ordning_steg3_284.py::test_html_eld_rok_hint_innanfor_rokror_wrap PASSED
tests/test_ordning_steg3_284.py::test_html_eld_rok_hint_efter_label_och_fore_forifylld PASSED
tests/test_ordning_steg3_284.py::test_html_eldp3_ordning_byggnad_vaning_rum_canvas PASSED
tests/test_ordning_steg3_284.py::test_ledtext_visuellt_under_rubriken[viewport0] PASSED
tests/test_ordning_steg3_284.py::test_ledtext_visuellt_under_rubriken[viewport1] PASSED
tests/test_ordning_steg3_284.py::test_sektionsordning_steg3_visuellt[viewport0-True] PASSED
tests/test_ordning_steg3_284.py::test_sektionsordning_steg3_visuellt[viewport0-False] PASSED
tests/test_ordning_steg3_284.py::test_sektionsordning_steg3_visuellt[viewport1-True] PASSED
tests/test_ordning_steg3_284.py::test_sektionsordning_steg3_visuellt[viewport1-False] PASSED
tests/test_ordning_steg3_284.py::test_hela_flodet_0162_till_handlingar_fungerar PASSED
10 passed, 1 warning in 80.75s (0:01:20)
```

Inga befintliga tester andrade (hint-tester i `test_stosledtext_219.py` + `test_rokror_forifyllning_211.py` provar bara `display` och text — fortsatt grona).

EFTER-bilder:
```
output/korningar/284/efter_rokror_dator.png  (ledtext under rubriken)
output/korningar/284/efter_rokror_iphone.png (ledtext under rubriken, 320x188)
output/korningar/284/efter_steg3_dator.png   (byggval overst -> vaning -> rum -> canvas)
output/korningar/284/efter_steg3_iphone.png  (samma ordning pa iPhone 390x844)
```

Beskrivning efter visuell inspektion: FORE_rokror visar ledtexten OVANFOR rubriken `ROKRORDIAMETER (MM)` i modell-sektionen; EFTER_rokror visar rubriken ovanfor och ledtexten under, direkt fore segment-knapparna 100/150/200/Annat. FORE_steg3 visar rum/vaning overst och byggval under "Markera placering"; EFTER_steg3 visar byggval overst, darefter vaning, rum, "Markera placering" + canvas.

Hela sviten mot nystartad server (standardmiljo):
```
2676 passed, 5 skipped, 57 warnings in 2000.18s (0:33:20)
```

Fallna kommandon (ur `output/granskning/284.md`):
- 2026-10-26T08:46:53Z exit=1 `python3 scripts/sess284_shot.py fore` (networkidle timeout, byttes till domcontentloaded)
- 2026-10-26T09:53:05Z exit=1 `lsof -i :8000` (port 8000 fri — exit 1 ar normalt nar inga poster)

Commit med STATUS.md i samma commit:
```
[main 00b7a34] feat(session284): ledtexten under rubriken Rokrorsdiameter + ny ordning i planritningssteget (byggnad, vaningsplan, rum, planritning)
 5 files changed, 459 insertions(+), 29 deletions(-)
```

Push origin/main:
```
To https://github.com/MaxWallin/StartKlart.git
   5cf1443..00b7a34  main -> main
```

`scripts/spegla_docs.py`:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad, port 8000 fri (lsof -i :8000 ger tomt):
```
(ingen utdata)
```

`scripts/granska.py --session 284 --bas 5cf1443`:
```
SKREV /Users/max/StartKlart/output/granskning/284.md
```

Rapporten skriven till `output/korningar/284/rapport.md`.

`scripts/gallra_lokalt.py --radera`:
```
Antal: 7
Raderade: 7
```

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## Forslag

1. Ta bort hjalpskriptet `scripts/sess284_shot.py` nar session 284 ar arkiverad — det ar sessionsspecifikt och hor inte hemma i repot langsiktigt. Alt. flytta till `scripts/arkiv/`.
2. `_oppna_steg3`-logiken i test_ordning_steg3_284.py tvingar sektionerna att synas via `classList.remove('hidden')`. Om det senare blir aktuellt att verifiera verklig dold/synlig-logik (t.ex. att vaning doljs vid antal_van=1 oavsett ordning), lagg till ett separat test for det.

## HEAD

- HEAD lokalt: `00b7a3463f82b4c6b59a6e6a9d9241ba36e4a731`
- origin/main: `00b7a3463f82b4c6b59a6e6a9d9241ba36e4a731`
- VPS: ej kontrollerad
