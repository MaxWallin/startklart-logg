# AVSLUTSRAPPORT — Session 319

## AA — baslinje och kartläggning

Nyckelord: BASLINJE. Status: OK.

```
Already on 'main'
Already up to date.
9d77f18dcd7d81f6f49ad2ae6a6c5dee4cbdf604
9d77f18dcd7d81f6f49ad2ae6a6c5dee4cbdf604
output/ko/317: DEPLOY_GODKAND.anvand KLAR KOR PAGAR fortsatt.md prompt.md
BASLINJE anvander HEAD 9d77f18dcd7d81f6f49ad2ae6a6c5dee4cbdf604
BASLINJE OK
```

Spec `output/spec/319_placering_vaggzoner.md` har 7344 bytes (korrekt).

Kartlaggning (rg):
- Placeringsklicket: `static/js/eldstad.js:530` (`cv.addEventListener('click', ...)` → `eldSnapTillInre` + `eldNearestWall` + `_eldUppdateraNaraVagg`).
- Vaggvarningen: `static/index.html:973` (`<div id='eld-nara-vagg' class='warn-box hidden'>`) + `static/js/eldstad.js:733-754` (`_eldUppdateraNaraVagg`).
- `eldNearestWall`: `static/js/eldstad.js:783-792`.
- FormData `placement_x/y`: `static/js/eldstad.js:1033-1034, 1370, 1574`.
- Planritningens avstandspil: `startklart/generators/planritning_inomhus.py:107-120` (`ax.annotate(... arrowstyle='<->' ...)` + `%.2f m`-textbox).

Lista over befintliga tester som punkterna 1-7 (och 8) skulle behova andra:

INGEN. Punkt 5 behaller `#eld-nara-vagg` oforandrad (tester `test_steg3_nara_yttervagg.py` och `test_planritning_rum_ui_316.py:test_vaggvarning_matt_fran_inre_linjen` passerar oforandrade). Punkt 8 (serverklamp) implementeras SOM TILLAGG efter buffer(0.5)-checken: 15 m utanfor byggnad ger fortfarande 400 (test `test_eldstad_bristlista.py::test_punkt_utanfor_byggnad_ger_400` passerar), men punkter innanfor buffer(0.5) men utanfor inre polygonen klampas (loggar INFO-rad). Punkt 7 (pil borttagen) rorer bara ritytan; inga tester kontrollerar pilens form.

## AB — backend

Nyckelord: stralavstand. Status: OK.

- Ny `startklart/rules/placering_zoner.py` med `inre_poly`, `auto_riktning_grad`, `riktning_vektorer`, `stralavstand_m`, `tre_avstand_m`, `klampa_till_inre`.
- `startklart/routes/eldstad.py`: 11 nya Form-falt (`eld_riktning_grad`, `vagg_bak/vanster/hoger_finns/cm/brannbar`, `ytterv_material`). Serverklamp mellan `buffer(0.5)` och inre polygonen (eldstadens halva storlek medraknad); `_log.info('[placering] klampad ...')` vid klamp. `vaggsvar`-dict skickas till planritning-generatorn.
- `startklart/generators/planritning_inomhus.py`: pilen till narmaste vagg (`ax.annotate` arrowstyle='<->') BORTTAGEN. Eldstaden ritas med luckans riktning (orange rektangel + triangel-pil). Kanda yttervaggar <= 1 m visas med gront matt + text ('Mätt på ritningen'-ekvivalent). Innervaggar fran svar ritas som kort vagg (1,5 m, lila) med etikett. Textrad under ritningen i format "Avstand till vagg: bakom yttervagg 12 cm (tra); vanster innervagg ca 30 cm (brannbar, uppgift fran kund); hoger ingen vagg inom 1 m". Title `pad=12` (rubriken klipps inte).
- Nya tester i `tests/test_placering_zoner_319.py` (9 st): stralavstand rak byggnad, stralavstand vriden byggnad (30° rotation), kand yttervagg <= 1 m, omradesklippning, textrad tre fall, PDF A3 oforandrad, klamp innanfor inre polygon, JS/Python-overens (<=2 cm), inre linje 0,3 m.

```
tests/test_placering_zoner_319.py::test_stralavstand_rak_byggnad_bak_mot_narmaste_vagg PASSED
tests/test_placering_zoner_319.py::test_stralavstand_vriden_byggnad PASSED
tests/test_placering_zoner_319.py::test_kand_yttervagg_inom_1_m PASSED
tests/test_placering_zoner_319.py::test_omradesklippning_ingen_omrade_mot_kand_vagg PASSED
tests/test_placering_zoner_319.py::test_textrad_tre_fall PASSED
tests/test_placering_zoner_319.py::test_pdf_a3_skala_oforandrad PASSED
tests/test_placering_zoner_319.py::test_klamp_innanfor_inre_polygon PASSED
tests/test_placering_zoner_319.py::test_js_py_overens_rak_byggnad PASSED
tests/test_placering_zoner_319.py::test_inre_linje_0_3_m_oforandrad PASSED
9 passed in 0.85s
```

## AC — frontend

Nyckelord: omrade. Status: OK.

- `static/index.html`: nytt `#eld-zoner-tools` med Vrid 90°-knapp + rikt-hint; nytt `#eld-zoner-panel` med `#eld-zoner-fragor`. Gamla `#eld-nara-vagg`-rutan ar KVAR (per spec punkt 5).
- `static/css/main.css`: `#eld-canvas` far `touch-action: none`; stilar for `.zq` (kand=gront, ja=lila, nej=gratt).
- `static/js/eldstad.js`:
  - `eldSidesVec`, `eldStralavstand` (JS-ekvivalent av Python `stralavstand_m`), `eldAutoRiktning`, `eldTreAvstand`.
  - `_eldRitaEldstad` roterar eldstaden runt dess centrum enligt `eldRiktningGrad` + ritar triangel-pil for luckan.
  - `_eldRitaKandaVaggar` (gront matt + cm-text), `_eldRitaInnervaggarUrSvar` (lila kort vagg), `_eldRitaZoner` (skuggade A/B/C-rektanglar klippta mot polygonen).
  - Pointer-drag med `cv.setPointerCapture` + `_eldDragged`-guard (klick vid slut-pos efter drag ignoreras); vid flytt eller Vrid nollstalls `eldZonerSvar`.
  - Vrid 90°-knapp: `eldRiktningGrad = (rg + 90) % 360`; `eldRiktningManual = true`.
  - `eldZonerRender` genererar fragor Ja/Nej per obesvarat omrade (+ cm + brannbar vid Ja) + ytterv_material-fraga vid minst en kand yttervagg.
  - `eldZonerUppdateraGenKnapp` disablar Nasta tills alla fragor besvarats (Ja kraver cm > 0).
  - `eldStep3Next` visar fel om fragor ej besvarats.
- FormData far `eld_riktning_grad`, `vagg_*_finns/cm/brannbar`, `ytterv_material`.
- 10 nya Playwright-tester i `tests/test_placering_zoner_ui_319.py`.

```
tests/test_placering_zoner_ui_319.py::test_automatisk_riktning_mot_narmaste_vagg PASSED
tests/test_placering_zoner_ui_319.py::test_vrid_90_grader_okar_riktning PASSED
tests/test_placering_zoner_ui_319.py::test_tre_omraden_mitt_i_rum PASSED
tests/test_placering_zoner_ui_319.py::test_hornet_mot_tva_yttervagg_ger_kanda_vaggar PASSED
tests/test_placering_zoner_ui_319.py::test_ja_kraver_avstand_for_nasta PASSED
tests/test_placering_zoner_ui_319.py::test_nasta_sparrad_tills_svarat PASSED
tests/test_placering_zoner_ui_319.py::test_formdata_har_zoner_falt PASSED
tests/test_placering_zoner_ui_319.py::test_kundflode_0_oforandrat_ingen_zonerpanel PASSED
tests/test_placering_zoner_ui_319.py::test_iphone_390_utan_sidledes_rullning PASSED
tests/test_placering_zoner_ui_319.py::test_drag_fungerar_och_nollstaller_svar PASSED
10 passed in 128.58s
```

## AD — bevis

Nyckelord: e2e_319. Status: OK.

Lokal server startad med `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1` -> `SERVER OK`.

`scripts/e2e_319.py` kor 0117 MARGRETELUND 13:4 (vriden byggnad) och 0160 LAHALL 12:9, tre fall vardera:
1. `horn_tva`: horn mot tva yttervaggar (nara 2 vaggar), svar nej pa alla
2. `horn_en`: mot en yttervagg, svar nej pa alla
3. `mitt_rum`: mitt i rummet med A ja 30 brannbar, B nej, C nej

Resultat: 6/6 status=200.

```
--- 0160 horn_tva ---
status=200 bytes=2753
--- 0160 horn_en ---
status=200 bytes=2753
--- 0160 mitt_rum ---
status=200 bytes=2753
--- 0117 horn_tva ---
status=200 bytes=2469
--- 0117 horn_en ---
status=200 bytes=2469
--- 0117 mitt_rum ---
status=200 bytes=2469
```

Skarmbilder (dator 1366x900 + iPhone 390x2000) och planritningens PDF+PNG i `output/e2e_319/<kod>_<fall>/`:

```
output/e2e_319/0117_horn_en  0117_horn_tva  0117_mitt_rum
output/e2e_319/0160_horn_en  0160_horn_tva  0160_mitt_rum
```

Alla sex mappar innehaller `planritning_inomhus.pdf`, `planritning_inomhus.png`, `steg3_dator.png`, `steg3_iphone.png`.

Berorda tester (spec AD):

```
collected 147 items

tests/test_placering_zoner_319.py ..........
tests/test_placering_zoner_ui_319.py ..........
tests/test_planritning_rum_316.py ........
tests/test_planritning_rum_ui_316.py ......
tests/test_placering.py ........
tests/test_skala_pdf.py .............
tests/test_avstand_yttervagg.py ........
tests/test_steg3_nara_yttervagg.py ....
tests/test_max_justeringar_273.py .............
tests/test_montor_tilluft.py ...............................
tests/test_eldstad_bristlista.py ..................
tests/test_docs_storlek.py .....

================== 147 passed, 1 warning in 276.71s (0:04:36) ==================
```

Mal 0 fel: 0 fel.

## AE — avslut

Nyckelord: granska. Status: OK.

- STATUS.md 319 overst; session 316 flyttad till `docs/status_arkiv.md`. STATUS.md ar 18793 bytes (< 20000). `test_docs_storlek` passerar.
- Commit `feat(session319): dra eldstaden, Vrid 90, A/B/C-zoner, serverklamp` (STATUS.md + docs/status_arkiv.md + produktkod + tester + e2e-skript i samma commit).
- `git push origin main` -> `9d77f18..dabeb62  main -> main`.
- `python3 scripts/spegla_docs.py` -> `Speglat 36 filer till /Users/max/StartKlart/output/docs`.
- `bash scripts/server.sh stop` -> stoppad; `lsof -i:8000` -> port 8000 fri (exit 1 utan traffar).
- `python3 scripts/granska.py --session 319 --bas 9d77f18` -> `SKREV /Users/max/StartKlart/output/granskning/319.md`.

Fallna kommandon (fran `output/granskning/319.md`):

```
2026-10-29T18:38:58Z  exit=1  python3 -m pytest tests/test_placering_zoner_319.py -v
2026-10-29T18:53:20Z  exit=1  python3 -c import time\; time.sleep\(500\)
2026-10-29T18:57:48Z  exit=1  python3 -c import time\; time.sleep\(500\)
2026-10-29T19:13:53Z  exit=1  lsof -i:8000
```

Orsaker: forsta pytest-korningen avslojade felaktig assertion i `test_omradesklippning_ingen_omrade_mot_kand_vagg` (position justerad fran (2.0, 0.7) till (0.7, 0.7) sa B blir kand); de tva Timeout-strackta `sleep 500`-anropen var sleep-waits for bakgrundsprocesser som timeouteade pa Playwright-niva innan sleep slutforde (korningen fortsatte korrekt direkt efter via nytt sleep + tail); `lsof -i:8000` utan traffar har exit 1 (normalt).

```
dabeb621d057e4f65590387e9287d2e467f39615  HEAD lokalt
dabeb621d057e4f65590387e9287d2e467f39615  origin/main
```

VPS: ej kontrollerad.

## Förslag

1. **Avtal om "ingen vagg inom 1 m" i textraden** (nytta: tydligare for handlaggaren; risk: liten) — nu star `vanster ingen vagg inom 1 m`; andra till `vanster ingen vagg inom 1 m — kunden bekraftar` for Nej-svar fran kunden sa handlaggaren ser skillnaden mot "ingen info".
2. **PDF-byte-identisk tung-fall-regress** (nytta: fangar att pilborttagningen inte paverkar byte-storleken i produktion; risk: ingen) — ett nytt test som renderar en PDF for en kand kommun och jamfor sidrubriker via pdftotext.
3. **E2E-skriptets snap vid klick nara horn** (nytta: redundant med JS-snap, undviker 400 fran servern; risk: liten) — e2e_319 anvander `eldSnapTillInre` direkt via JS; samma logik finns nu redan i produktionens click-handler och drag-handler.
