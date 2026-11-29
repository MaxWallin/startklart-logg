# Session 528b — rapport

## ADW — andring

Status: OK

Steg 3: anvandaren justerar avstandet till vald innervagg med knapparna
`-` och `+` (5 cm per klick, standard 0,50 m, intervall 0,05–0,95 m).
Planritningen ritar innervaggen pa det avstandet och pilen far
`N,NN m`. 528-buggen (innervaggen ritades pa yttervaggens insida via
`is_normal=False` fallback) kan inte uppsta nar `innervagg_avstand_m`
skickas — den nya grenen i `_hitta_innervagg_linje` ritar alltid pa
exakt avstand utan ring-reserv.

Andringar:
- `static/js/eldstad.js`: nya konstanter `ELD_INNERV_AVST_{DEFAULT,MIN,
  MAX,STEG}_M` (0.50 / 0.05 / 0.95 / 0.05). State
  `eldZonerSvar.innervagg_avstand_m` (map `sida -> m`).
  `_eldSetInnervFinns`/`_eldToggleInnervSida`/`_eldJusteraInnervAvst`
  haller mapen i synk. `_eldByggInnervRuta` renderar en rad per vald
  sida: rubrik `Avstand till innervagg (framfor)`, hjalptext `Mat fran
  eldstadens kant till vaggen`, knappraden `-`/`0,NN m`/`+` (knappar
  44x44 px, aria-label `Minska avstand 5 cm` / `Oka avstand 5 cm`,
  `disabled` vid gransen, keyboard-fokuserbara). Kanvas-forhandsvisningen:
  `_eldInnervaggSegment(..., avstandM)` + `_eldPilarTva` +
  `_eldRitaInnervaggarUrSvar` laser mapen — innervagg-linjen och pilen
  flyttas i realtid medan anvandaren klickar. Submit:
  `fd.append('innervagg_avstand_m', JSON.stringify({<sida>:<m>}))`.
  `eldZonerRender` tappar `!_KUNDFLODE`-tidig-retur (panelen renderas
  aven i montorsflodet nar placering finns; `test_placering_zoner_ui_319:
  test_kundflode_0_oforandrat_ingen_zonerpanel` passerar fortfarande da
  dess `_satt_canvas` inte anropar `eldZonerRender` i kf=0).
- `startklart/routes/eldstad.py`: ny Form-parameter
  `innervagg_avstand_m` + ny helper `_parse_innervagg_avstand_m`
  (JSON-dict `sida -> float`, kontrollerar sida mot `_OK_SIDA`, kastar
  `HTTPException(400, 'Avstand till innervagg: vardet maste vara mellan
  0,05 och 0,95 m.')` nar raw utanfor, avrundar till narmaste 0,05).
  `_vaggsvar['innervagg_avstand_m']` = mapen.
- `startklart/rules/placering_zoner.py:pilar_tva`: laser
  `vaggsvar.get('innervagg_avstand_m')` och skickar per-sida avstand
  till `innervagg_segment`; pilens `dist_m` + label blir anvandarens
  exakta varde med `pil_text_m_tva_dec`.
- `startklart/generators/planritning_inomhus.py:_hitta_innervagg_linje`
  tar `avstand_m` — nar den anges ritas innervaggen alltid pa exakt
  avstand fran kanten (ring-reservlogiken kors aldrig).
  `_draw_planritning_content` passar `avstand_m` vidare och satter
  `pil['label']`/`dist_m` fran anvandarens varde.
- Cacheversion `?v=20261114a` -> `?v=20261114b` (12 forekomster).
- Ny CSS i `static/css/main.css`: `.btn-step` (44x44 px, focus-visible),
  `.zq-avst`, `.zq-avst-row`, `.zq-avst-val` (tabular-nums).

Ny `tests/test_innervagg_knappar_528b.py` 7 fall (a–f):

```
tests/test_innervagg_knappar_528b.py::test_a_api_avstand_0_65_framfor_pdf_text_och_geometri PASSED
tests/test_innervagg_knappar_528b.py::test_b_fallet_saknas_beter_sig_som_528 PASSED
tests/test_innervagg_knappar_528b.py::test_c_vardet_utanfor_grans_ger_400 PASSED
tests/test_innervagg_knappar_528b.py::test_d_playwright_dator_kf1 PASSED
tests/test_innervagg_knappar_528b.py::test_d_playwright_iphone_kf1_pdf_har_0_65 PASSED
tests/test_innervagg_knappar_528b.py::test_e_playwright_kf0_raden_syns PASSED
tests/test_innervagg_knappar_528b.py::test_f_lahall_12_9_innervagg_framfor_0_80_inte_pa_yttervagg PASSED
======================== 7 passed, 6 warnings in 41.19s ========================
```

`tests/test_innervagg_matt_528.py` orort (8 testfall, 528 ej
deployad — inget test foll).

Fullstandig korning av specificerade testfiler:

```
$ pytest tests/test_innervagg_knappar_528b.py tests/test_innervagg_matt_528.py tests/test_plan*.py tests/test_placering*.py tests/test_innervagg*.py tests/test_frontend_sektioner.py tests/test_frontend_kontrakt.py tests/test_frontend_eldstad_behavior.py tests/test_cacheversion_519.py tests/test_docs_storlek.py
================= 181 passed, 6 warnings in 438.22s (0:07:18) ==================
```

0 failed, 0 skipped (server kordes, Playwright-tester kordes).

Bilder via riktigt flode (`output/e2e_528b/bilder.py`) till
`output/e2e_528b/`:

```
skrev /Users/max/StartKlart/output/e2e_528b/steg3_knapprad_iphone.png
skrev /Users/max/StartKlart/output/e2e_528b/steg3_knapprad_dator.png
skrev /Users/max/StartKlart/output/e2e_528b/_plan_0_65.pdf skala=1:100 papper=A4
--- sida 1 ---
'Planritning – Eldstad (skala 1:100)'
'LAHÄLL 12:9'
'VARDAGSRUM'
'Innervägg inom 1 m från eldstaden: framför.'
'Ytterväggens insida'
'Brandavstånd 500\xa0mm'
'0,65 m'
'3,7 m'
'Skala 1:100 (A4)'
sha256(PDF): d89d22dc9f1fc1373ed0082d12b374871967bbabc08aa1cb4d43b171e110bd93
skrev /Users/max/StartKlart/output/e2e_528b/planritning_0_65_framfor.png
skrev /Users/max/StartKlart/output/e2e_528b/_lahall_0_80.pdf skala=1:100 papper=A4
--- LAHALL sida 1 ---
'Planritning – Eldstad (skala 1:100)'
'LAHÄLL 12:9'
'VARDAGSRUM'
'Innervägg inom 1 m från eldstaden: framför.'
'Ytterväggens insida'
'Brandavstånd 500\xa0mm'
'0,80 m'
'3,1 m'
'Skala 1:100 (A4)'
skrev /Users/max/StartKlart/output/e2e_528b/planritning_lahall_12_9_framfor_0_80.png
```

Bildbeskrivning:
- `steg3_knapprad_iphone.png` (390x844): Mobilvy av steg 3-panelen.
  'Ja' aktiv (bla outline), 'Framfor' aktiv, raden 'Avstand till
  innervagg (framfor)' + hjalptext 'Mat fran eldstadens kant till
  vaggen', knappraden `-` / `0,65 m` / `+` med stora vita knappar;
  under raden 'Ar vaggen av brannbart material...' med Ja/Nej/Vet ej.
- `steg3_knapprad_dator.png` (1440x900): Desktop-vy, samma panel i
  bredare layout — Framfor/Vanster/Hoger/Bakom pa en rad.
- `planritning_0_65_framfor.png` (12.4x8.7 hus, placering (2.0, 4.35),
  rg=0 ja/framfor avstand=0.65): orange eldstad med rod streckad
  brandavstandscirkel, lila markerat omrade, kort lila innervagg-linje
  vertikalt till vanster om eldstaden med gron pil och etikett
  `0,65 m`. Separat yttervaggspil uppat med etikett `3,7 m`.
  Innervaggen ligger inte pa yttervaggens insida.
- `planritning_lahall_12_9_framfor_0_80.png` (LAHALL 10.6x13.7, (1.5,
  10.0), rg=0 ja/framfor avstand=0.80): eldstad vid vastra sidan,
  innervagg-linjen pa x=0.45 (tydligt inne i rummet, inte pa dashed
  ytterv. insida vid x=0.30); exakt en pil `0,80 m` for innervaggen
  och en yttervaggspil `3,1 m` uppat. 528-buggen med tva pilar till
  samma yttervagg-position existerar inte.

Nyckelord: innervagg_avstand_m.

## ADX — dokument

Status: OK

STATUS.md: `## Session 528b (2026-11-14) — Innervagg: avstand med - / +
(5 cm)` overst, 'Senast uppdaterad: 2026-11-14 (session 528b)'. Aldsta
session (526) flyttad overst i `docs/status_arkiv.md`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   19990 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
   28597 total
```

STATUS.md 19990 B < 20000 B. CLAUDE.md 8607 B < 30000 B.

`pytest tests/test_docs_storlek.py`:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.13s ===============================
```

Nyckelord: STATUS.

## ADY — avslut

Status: OK

Commit + push:

```
[main 80d8c7a] 528b: innervagg-avstand med -/+ (5 cm) i steg 3
 7 files changed, 541 insertions(+), 32 deletions(-)
 create mode 100644 tests/test_innervagg_knappar_528b.py
[main 661d711] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 24 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   ae20323..661d711  main -> main
```

spegla_docs.py:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad via `bash scripts/k.sh bash scripts/server.sh stop`.

granska.py --session 528b --bas ae203237348d1ef8884deb821e1d418c70f05e8c:

```
SKREV /Users/max/StartKlart/output/granskning/528b.md
```

Nyckelord: granska.

## Forslag

- Innervagg-pilens gren fran kanten korsar ibland eldstaden nar avstandet
  ar litet (t.ex. 0,05 m). Pil-etiketten hanteras av `_rita_pil_vagg`
  (undviker eldstad-bbox) men sjalva pilen ritas mellan kant och fot
  utan omvag. Oftast ar kanten bredvid eldstaden (inte over) sa det ar
  inget visuellt problem — men for anvandarens val `vanster`/`hoger`
  med smal eldstad kan pilen bli knappt synlig. Overvag kort avtagning
  av eldstadsrektangeln eller offset av pilstartpunkten.
- Spec 528b sager inget om vad som hander nar anvandaren sedan tar bort
  sidan (`_eldToggleInnervSida` raderar entryt ur mapen). Om anvandaren
  val sidan igen satts avstandet till 0,50 m — inget minne av tidigare
  varde. Overvag att behalla senaste vardet per sida.
- `innervagg_avstand_m` lagras bara i `_vaggsvar` — inget sparas i
  eldstadens metadata eller beslutsloggen. Om fler sidor valjs (t.ex.
  framfor + vanster bada med olika avstand) accepteras det av allt,
  men ingen rapport eller statistik visar det. Overvag loggning till
  granskning-rapporten.

HEAD lokalt: 661d711c421429ad272c63f2a44b860c4efb2678
origin/main: 661d711c421429ad272c63f2a44b860c4efb2678
(VPS ej kontrollerad)
