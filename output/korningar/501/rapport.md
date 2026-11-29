# Avslutsrapport session 501 — Fasadritningen som tv\u00e5 A3-blad

## ZL — baslinje

Status: OK. Nyckelord: BASLINJE.

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD
2dca965a9c36daed27785f00dd3574c5ec9bd0dc

$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/501_fasadritning_tva_blad.md
    6514 /Users/max/StartKlart/output/spec/501_fasadritning_tva_blad.md
```

Baslinjekorning av de nio till\u00e5tna testfilerna + test_regelgaranti_434 +
test_skorsten_sida_484 + test_not_under_nock_496:

```
tests/test_fasadritning_y4.py ....................
tests/test_fasadritning_z5.py ...........
tests/test_fasadritning_aa.py ..................
tests/test_skala_ritningar_409.py ..........
tests/test_fasadlayout_449.py ...
tests/test_rattning_411.py ......................
tests/test_not_layout_496b.py ........
tests/test_cc_samma_ui_pdf_496.py ..
tests/test_steg4_rader_414.py sssss........
tests/test_regelgaranti_434.py ..........
tests/test_skorsten_sida_484.py .....s
tests/test_not_under_nock_496.py .....
================= 124 passed, 6 skipped, 6 warnings in 44.83s ==================
```

Lahall 12:9 SO-fallet renderat med dagens generator till
`output/korningar/501/fore.png` (meta: langsida_mm=124.0, gavel_mm=87.0,
sidformat=A3, avstand_cc_nock_m=3.66).

```
langsida_mm 124.0
gavel_mm 87.0
sidformat A3
avstand_cc_nock_m 3.66
```

## ZM — generatorn

Status: OK. Nyckelord: namnruta.

`startklart/generators/fasadritning.py` omskriven till tva A3-figurer via
`PdfPages`. Nya `_rita_ram`, `_rita_namnruta`, `_rita_nyckelplan`,
`_bygg_blad_1`, `_bygg_blad_2`; `_rita_skalstock` skalbar; `_rita_matt_vy`
med `Takfot`-etikett; `_rita_vy_gavel` ritar taklutningsbage med grad;
`_vy_rubrik` versaler. Linjebredder `_LW_KONTUR_PT=0,5 mm`,
`_LW_MATT_PT=_LW_HJALP_PT=0,18 mm`. Berakningsfunktioner (`_rakna_nock`,
`_berakna_nvi_info`, `valj_vyer`, `_bygg_nvi_text`, `_bygg_not1_text`)
or\u00e4rda per spec.

Sex fall renderade till `output/korningar/501/` + forhandsvisning staplad:

```
1_lahall_sadeltak skala_b1=50 skala_b2=50 langsida_mm_blad1=248.0 gavel_mm_blad2=174.0
preview: saved (2480x3506, stapel blad 1 overst)
2_pulpettak_12x8 skala_b1=50 skala_b2=50 langsida_mm_blad1=240.0 gavel_mm_blad2=160.0
3_valmat_15x10 skala_b1=50 skala_b2=50 langsida_mm_blad1=300.0 gavel_mm_blad2=200.0
4_platt_15x10 skala_b1=50 skala_b2=50 langsida_mm_blad1=300.0 gavel_mm_blad2=200.0
5_utanpaliggande_gavel skala_b1=50 skala_b2=50 langsida_mm_blad1=240.0 gavel_mm_blad2=160.0
6_stor_20x9 skala_b1=100 skala_b2=50 langsida_mm_blad1=200.0 gavel_mm_blad2=180.0
```

Bilderna oppnade och verifierade visuellt:

- **Lahall-F-01** (blad 1): `FASAD MOT \u00d6STER (A)` + `L\u00e5ngsida \u00b7
  Skala 1:50`. Fasad 248 mm bred med chimney uppe till vanster, Takfot 2,70
  m och Nock 4,92 m lodrata matt till vanster, Skorstenens topp 5,92 m +
  Skorsten over nock 1,00 m lodrata matt till hoger, 12,4 m bredd under,
  markskraffering under marklinjen, skalstock 0-5 m nere till vanster,
  ANM\u00c4RKNINGAR i smal hoger-kolumn (NVI 3000 fall 2 + cc 3,66 m +
  allmant), nyckelplan med A-pil och N-pil nere till hoger (ingen skala),
  namnruta 180x48 mm med alla nio celler (Fastighet Lahall 12:9, Kommun
  T\u00e4by kommun, Innehall 'Fasad A (l\u00e5ngsida), nyckelplan', Skala
  1:50 (A3), Datum 2026-11-11, Ritad av StartKlart, Ritningsnummer F-01,
  Blad 1/2, Status F\u00f6r anm\u00e4lan).
- **Lahall-F-02** (blad 2): `FASAD MOT S\u00d6DER (B)` + `Gavel \u00b7 Skala
  1:50`. Gavel 174 mm bred med sadel, 27-grader taklutningsbage, Skorsten
  med cc-matt `Avstand cc skorsten\u2013nock 3,66 m` overst, Skorstenens
  topp och over takbelaggning, planskiss 1:200 med A/B-pilar och Eldstad/
  skorsten-ledare, ANM\u00c4RKNINGAR i tva kolumner ovanfor namnrutan.
- **Stor 20x9-F-01** visar `FASAD MOT S\u00d6DER (A)` + `L\u00e5ngsida \u00b7
  Skala 1:100` med 20,0 m bredd, 200 mm pa A3 (langd*20=400 mm > 300 mm
  tr\u00f6skeln -> fallback till 1:100 enligt skalregeln); namnrutans Skala
  visar `1:100 (A3)`, Ritningsnummer F-01, Blad 1/2.

## ZN — tester

Status: OK. Nyckelord: get_drawings.

Ny `tests/test_fasadritning_tva_blad_501.py` (10 testfunktioner): 2 A3-
sidor, rubriker + Blad-numrering per sida, langsida 248 mm pa blad 1 och
gavel 174 mm pa blad 2 via `get_drawings`, namnruta 180x48 mm inom ramen
pa bada blad, linjebredder 0,5/0,18 mm, inga textspans korsade av linjer,
ingen radbrytning tal/enhet, skalregel 20x9 -> blad 1 i 1:100, namnrutans
falt ur `kommunnamn_fullt()` + `_bet_utan_kommun()`, forhandsvisningen
staplad PNG.

Till\u00e5tna testfiler uppdaterade till ny layout: `test_fasadritning_y4`
(2 sidor A3, Skala 1:50, FASADRITNING, L\u00e5ngsida/Gavel),
`test_fasadritning_z5` (Skala 1:50 per blad, Takfot-etikett),
`test_fasadritning_aa` (versaler FASAD MOT ...), `test_skala_ritningar_409`
(248/174, 300/200, 240/160, vagg 55 mm och nock 98,4 mm i 1:50,
skalstock 20x2,5 mm totalt 100 mm, namnruta-overlap), `test_fasadlayout_449`
(ANM\u00c4RKNINGAR-rubrik horisontell till hoger, overlap-check mot
namnruta), `test_rattning_411` (cc-matt pa page[1] * 20 for sadeltak_mitt;
valmat_valmning cc-matt pa page[0] * 20).

Backward-kompatibla meta-nycklar: `langsida_mm`/`gavel_mm` behalls som
`langd*10`/`bredd*10`; nya `langsida_mm_blad1`/`gavel_mm_blad2`/
`skala_blad_1`/`skala_blad_2` for den faktiska skalan per blad.

K\u00f6rning av alla till\u00e5tna + regelgaranti + skorsten_sida +
not_under_nock + frontend_kontrakt + samtidighet_476 + docs_storlek:

```
================= 148 passed, 8 skipped, 6 warnings in 57.46s ==================
```

Full kundflodeskorning (KUNDFLODE=1) av alla fasad-relaterade filer:

```
============ 204 passed, 13 skipped, 6 warnings in 80.60s (0:01:20) ============
```

0 failed, inga nya skipped.

## ZO — avslut

Status: OK. Nyckelord: granska.

```
$ bash scripts/k.sh wc -c STATUS.md
   19109 STATUS.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.12s ===============================

$ bash scripts/k.sh bash scripts/server.sh status
stoppad

$ bash scripts/k.sh git log --oneline -3
b942eeb docs: uppdatera CLAUDE.md och STATUS.md
4e71dcc 501: fasadritningen som tva A3-blad med namnruta
2dca965 500: regressionstest for skorstenslistan (oavsett eldstad) + docs

$ bash scripts/k.sh git push origin main
   2dca965..b942eeb  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 501 --bas 2dca965a9c36daed27785f00dd3574c5ec9bd0dc
SKREV /Users/max/StartKlart/output/granskning/501.md
```

STATUS.md: ny rubrik 501 overst, 'Senast uppdaterad' -> session 501,
session 498 flyttad till docs/status_arkiv.md. Rapporten aven till
output/korningar/501/rapport.md.

## F\u00f6rslag

- Deploya 501 i session 502 (Max 'Deploya allt gr\u00f6nt'). Diffen ar 1
  commit (4e71dcc) + 1 docs-commit (b942eeb) sedan prod-commit 1005343;
  startklart/generators/fasadritning.py skrivs om helt, 7 testfiler
  uppdateras, 1 ny testfil.
- Ovanstaende layoutjusteringar lamnar lite overlap-risk nar vertikala
  m\u00e5ttetiketter (Skorstenens topp, over nock) skjuter ut 2-3 m pa
  l\u00e5ngsidan vid stor l\u00e4ngd (18-24 m) — fallback till 1:100
  trycker ihop till 1/2 av bredden sa att hoger-kolumnen (ANM\u00c4RKNINGAR
  + namnruta-overkant) f\u00e5r 60+ mm fritt. Vid l\u00e4ngder \u2265 25 m
  kommer labelns horisontella bredd ligga nara hogerramens innerkant —
  overvag at\u00e4rda i senare session om skarpa fall observeras.
- Preview-stapelen \u00e4r 2480x3506 px vid 150 dpi (bada bladen pa en
  PNG, bl\u00e4ger 1-overst). Inga JS-\u00e4ndringar; samma png_base64-falt.

## HEAD

- Lokalt: `b942eebf868fdc6b787a3e838d32df6bc4218aa1`
- origin/main: `b942eebf868fdc6b787a3e838d32df6bc4218aa1`
- VPS: ej kontrollerad.
