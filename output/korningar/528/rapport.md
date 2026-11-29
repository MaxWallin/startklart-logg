# Session 528 — rapport

## ADP — kartlaggning och andring

Status: OK

Kartlaggning: innervaggen skickas som `innervagg_finns=ja` +
`innervagg_sidor` + `innervagg_brannbar` (ingen koordinat). JS
`_eldInnervaggSegment` har `ELD_GRANS_M = 1.0` som fast placerings-
avstand. Servern: `pilar_tva` (`startklart/rules/placering_zoner.py:
361`) satter initialt `label=INNERVAGG_PIL_LABEL='< 1 m'` + `dist_m=
GRANS_KAND_M=1.0`; generatorn `_draw_planritning_content` i
`startklart/generators/planritning_inomhus.py` kallar `_hitta_
innervagg_linje` som returnerar `(LineString, is_normal)`. Referens-
punkt: pil['start'] = eldstadens ytterkant pa vald sida (samma som
yttervaggspilarnas start via `_rect_till_segment`).

Andring (a): ny `pil_text_m_tva_dec(d)` i `placering_zoner.py`
formaterar `'N,NN m'` (returnerar `INNERVAGG_PIL_LABEL` om `d` saknas
eller ar negativt).

Andring (b): i `_draw_planritning_content` satt `pil['label'] =
pil_text_m_tva_dec(hypot(mid - start))` nar `is_normal=False`
(verklig vagglinje pa inre polygonens ring), annars oforandrat
(bevarar '< 1 m' bade for is_normal=True och for sida utan linje).

JS/index.html rors inte (avstandet raknas pa servern).

Korning av specifierade tester:

```
$ bash scripts/k.sh python3 -m pytest tests/test_innervagg_matt_528.py tests/test_plan*.py tests/test_placering*.py tests/test_innervagg*.py tests/test_cacheversion_519.py tests/test_docs_storlek.py
================== 71 passed, 27 skipped, 6 warnings in 9.64s ==================
```

0 failed. Inga nya skipped. Inga `'< 1 m'`-tester foll (LAHALL-fallen
ger is_normal=True och bevarar '< 1 m').

Ny `tests/test_innervagg_matt_528.py` 8 testfall:

```
tests/test_innervagg_matt_528.py::test_formatter_tva_decimaler PASSED
tests/test_innervagg_matt_528.py::test_formatter_saknas_ger_default_label PASSED
tests/test_innervagg_matt_528.py::test_pdf_innervagg_vid_0_80_m_visas_som_0_80_m PASSED
tests/test_innervagg_matt_528.py::test_pdf_innervagg_vid_0_35_m_visas_som_0_35_m PASSED
tests/test_innervagg_matt_528.py::test_pdf_innervagg_koordinater_saknas_behaller_default PASSED
tests/test_innervagg_matt_528.py::test_pdf_innervagg_minst_1m_som_i_dag PASSED
tests/test_innervagg_matt_528.py::test_pdf_pil_0_80_m_ingen_overlapp_med_ovriga_etiketter PASSED
tests/test_innervagg_matt_528.py::test_dist_overensstammer_med_etikett PASSED
======================== 8 passed, 5 warnings in 2.04s =========================
```

Bild for Taby LAHALL 12:9 med innervagg 0,8 m:

```
skrev /Users/max/StartKlart/output/e2e_528/Planritning_exempel_innervagg_Lahall_12_9.pdf
skala=1:100 papper=A4
--- sida 1 ---
'Planritning – Eldstad (skala 1:100)'
'LAHÄLL 12:9'
'VARDAGSRUM'
'Innervägg inom 1 m från eldstaden: framför.'
'Ytterväggens insida'
'Brandavstånd 500\xa0mm'
'0,80 m'
'0,8 m'
'Skala 1:100 (A4)'
sha256(PDF): 3bde3bca1763b665689132c7cc336fd85cc8cefb5aab79bdd715b2ea7305e5dc
```

Bildbeskrivning (PNG 150 dpi `_sida1.png`): rektangulart hus (LAHALL
10.6x13.7), eldstaden sitter nara vanstra yttervaggen med orange
rektangel och lagoikon; rod streckad brandavstandscirkel (500 mm)
runt eldstaden; lila markerat omrade (zon inom 1 m runt eldstaden)
ligger kring eldstaden och nar fram till vanstra innervaggen (lila
vertikal linje); pilen fran eldstadens vanstra kant mot innervaggen
har etikett `0,80 m` (ny), pilen mot yttervaggen i andra riktningen
har etikett `0,8 m` (oforandrad yttervaggspil); rumsetikett
`VARDAGSRUM` till hoger om eldstaden; raden
`Innervagg inom 1 m fran eldstaden: framfor.` under ritningen.

Innervagg >=1 m i LAHALL mitt (fall e): dagens beteende bevaras —
is_normal=True ger `'< 1 m'` oforandrat; styrkt av
`test_pdf_innervagg_koordinater_saknas_behaller_default` och
`test_pdf_innervagg_minst_1m_som_i_dag`.

Nyckelord: 0,80 m.

## ADQ — dokument

Status: OK

STATUS.md: `## Session 528 (2026-11-14) — Planritning: exakt avstand
till innervagg` overst, 'Senast uppdaterad: 2026-11-14 (session 528)'.
Aldsta session (522) flyttad overst i `docs/status_arkiv.md`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   18361 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
   26968 total
```

STATUS.md 18361 B < 20000 B. CLAUDE.md 8607 B < 30000 B.

`pytest tests/test_docs_storlek.py` separat:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.12s ===============================
```

Nyckelord: STATUS.

## ADR — avslut

Status: OK

Commit + push:

```
[main 7407f34] 528: exakt avstand till innervagg i planritningen
 3 files changed, 161 insertions(+), 2 deletions(-)
 create mode 100644 tests/test_innervagg_matt_528.py
[main 18c094a] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 17 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   72d2618..18c094a  main -> main
```

spegla_docs.py:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

granska.py --session 528 --bas 72d2618352e7d71cbf360dd3a0e2dc05eba61448:

```
SKREV /Users/max/StartKlart/output/granskning/528.md
```

Nyckelord: granska.

## Forslag

- Harmonisera formatet mellan yttervaggspilar (ett decimal, `0,8 m`
  via `pil_text_m`) och innervaggspilar (tva decimaler, `0,80 m` via
  `pil_text_m_tva_dec`). Specen 528 kraver 2 decimaler for innervaggen
  men yttervaggarna behaller gammalt format — det blir visuellt
  inkonsekvent (se exempel_528 dar `0,80 m` och `0,8 m` ligger bredvid
  varandra). Antingen hoja yttervaggen till 2 decimaler eller sanka
  innervaggen till 1.
- Klientens canvas (static/js/eldstad.js) visar fortfarande `< 1 m`
  for innervaggen oavsett placering — avstandet berraknas bara pa
  servern. For att UI och PDF ska stamma vid trangre placeringar bor
  motsvarande logik laggas i `_eldHittaInnervaggLinje` + `_eldPilarTva`
  (med cacheversion `?v=` bumpad per test_cacheversion_519). Spec 528
  tillater JS-andring endast om avstandet behover skickas; har racker
  det att dubbla upp logiken pa klienten.
- Innervagg-flodet saknar helt satt att ange exakt position for den
  verkliga innervaggen (bara `framfor/bakom/vanster/hoger`). Nar
  eldstaden star mitt i ett stort rum placerar generatorn en
  artificiell linje 1 m fran eldstaden (is_normal=True) och visar
  `< 1 m` — kunden kan inte paverka det. Om Max vill ha verkligt matt
  aven i storre rum behovs ett nytt falt `innervagg_avstand_m` eller
  en kryssruta "rita vaggen som cirkel" i steg 3.

HEAD lokalt: 18c094a45423d0475078fd96c7a77d0862636d63
origin/main: 18c094a45423d0475078fd96c7a77d0862636d63
(VPS ej kontrollerad)
