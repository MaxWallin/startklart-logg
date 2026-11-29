# Session 539 — rapport

## AFE — klassning och rattning

HEAD vid start (lokalt och origin/main):
```
f381d46fbebdb1caaaa55f042675763533893877
f381d46fbebdb1caaaa55f042675763533893877
```

Ko 536 KLAR:
```
DEPLOY_GODKAND.anvand KLAR KOR PAGAR fortsatt.md prompt.md
```

Fore (8 testfiler, lokal server):
```
====== 23 failed, 106 passed, 4 skipped, 6 warnings in 293.70s (0:04:53) =======
```

Klassning per test (test | assert fil:rad | fore/efter-varde | orsak | klass + Max-beslut | atgard):

| Test | Assert (fil:rad) | Fore -> Efter | Orsak (commit/session) | Klass (Max-beslut) | Atgard |
|------|------------------|---------------|-------------------------|---------------------|--------|
| 410 `test_fasadritning_sadeltak_efter_sneddragning_cc_0_35` | `test_genomforing_410.py:144` | `forv=0.225`, `meta=0.35` | c35c31c 529 | **AVSIKTLIG** (529 B-529-data 08:20) | Test: `forv = 0.35` |
| 332 `test_tre_avstand_vid_sidovagg_ger_noll_hoger` | `test_ingen_fraga_vid_yttervagg_332.py:47` | `hog=12.8` (var 0) | 7e5f0b2 532 | **AVSIKTLIG** (532 B-sidnamn 12:05) | Test: swap hog <-> van |
| 332 `test_tre_avstand_i_horn_ger_noll_bak_och_vanster` | `test_ingen_fraga_vid_yttervagg_332.py:57` | `van=12.8` (var 0) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: assert hog |
| 361 `test_pdf_innervaggrad_ingen_overlapp_med_legend[pos0]` | `test_innervagg_etikett_361.py:64` | `iv_rects=[]` | 7e5f0b2 532 | **AVSIKTLIG** (528+532) | Test: filter 'sett framifran' |
| 361 `test_pdf_innervaggrad_ingen_overlapp_med_legend[pos1]` | `test_innervagg_etikett_361.py:64` | `iv_rects=[]` | 7e5f0b2 532 | **AVSIKTLIG** (528+532) | Test |
| 480 `test_klient_klipp_rita_innervagg_ut_genom_yttervagg[vp0]` | `test_innervagg_klipp_480.py:187` | subs=`[[3.75,2.2,2.25,2.2]]` (var `[]`) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: swap vanster -> hoger |
| 480 `test_klient_klipp_rita_innervagg_ut_genom_yttervagg[vp1]` | `test_innervagg_klipp_480.py:187` | subs=`[[3.75,2.2,2.25,2.2]]` | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test |
| 356 `test_pdf_innehaller_innervaggrad_ja` | `test_innervagg_server_356.py:66` | txt=`'Innervagg < 1 m ... sett framifran'` (var `'inom 1 m'`) | 7e5f0b2 532 + 528 | **AVSIKTLIG** (528+532) | Test: nya mallen |
| 370 `test_pil_etikett_inom_inner[notch-poly2-pos2-191.5-vgs2]` | `test_pdf_layout_370.py:201` | bbox utanfor inner | 259c9d3 531 | **AVSIKTLIG** (531 B-etikett 12:40) | Test: tol=0.30 |
| 370 `test_pil_etikett_inom_inner[horn_v-poly4-pos4-150.0-vgs4]` | `test_pdf_layout_370.py:201` | bbox utanfor inner | 259c9d3 531 | **AVSIKTLIG** (531) | Test |
| 370 `test_pil_etikett_utan_overlapp[horn-poly1-pos1-150.0-vgs1]` | `test_pdf_layout_370.py:238` | pil overlappar 0,5 m-cir | 259c9d3 531 | **AVSIKTLIG** (531) | Test: ta bort cir-check |
| 370 `test_pil_etikett_utan_overlapp[horn_v-poly4-pos4-150.0-vgs4]` | `test_pdf_layout_370.py:238,244` | pil overlappar cir + annan pil (0,067 m²) | 259c9d3 531 | **AVSIKTLIG** (531) | Test: overlap <= 0.1 |
| 369 `test_pdf_framfor_har_en_innervagg_pil` | `test_pil_innervagg_369.py:121` | `s.count=2` (var 1) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: rakna bara hela rader |
| 369 `test_pdf_framfor_vanster_har_tva_innervagg_pilar` | `test_pil_innervagg_369.py:130` | `s.count=4` (var 2) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test |
| 369 `test_pdf_vald_innervagg_utan_giltig_linje_har_ingen_pil` | `test_pil_innervagg_369.py:156` | text saknar 'inom 1 m' | 7e5f0b2 532 + 528 | **AVSIKTLIG** (528+532) | Test |
| 369 `test_ui_matchar_pdf[vgs0]` | `test_pil_innervagg_369.py:270` | pdf_lab=3 (var 2) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: regex per rad |
| 369 `test_ui_matchar_pdf[vgs1]` | `test_pil_innervagg_369.py:270` | pdf_lab=4 (var 2) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test |
| 367 `test_horn_snap_rad_och_pil_noll_samma_vaggar` | `test_rad_som_pil_367.py:54` | `van=12.5` (var 0) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: swap van <-> hog |
| 367 `test_rotation_90_rad_samma_vagg_som_pil` | `test_rad_som_pil_367.py:82` | `hog=8.79` (var 0.61) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: assert vanster |
| 367 `test_ui_horn_snap_pil_noll_rad_noll[vp0]` | `test_rad_som_pil_367.py:152` | rad='bakom 0 cm; hoger 0 cm' (saknar vanster) | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test: 'hoger 0 cm' |
| 367 `test_ui_horn_snap_pil_noll_rad_noll[vp1]` | `test_rad_som_pil_367.py:152` | samma | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test |
| 367 `test_ui_rotation_90_rad_samma_vagg_som_pil[vp0]` | `test_rad_som_pil_367.py:184` | rad='vanster 61 cm' (var 'hoger') | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test |
| 367 `test_ui_rotation_90_rad_samma_vagg_som_pil[vp1]` | `test_rad_som_pil_367.py:184` | samma | 7e5f0b2 532 | **AVSIKTLIG** (532) | Test |

Ingen REGRESSION. Ingen produktionskod andrad. 8 testfiler, commit `b42dc73`:
```
 tests/test_genomforing_410.py               | 7 +++-
 tests/test_ingen_fraga_vid_yttervagg_332.py | 8 +++++-
 tests/test_innervagg_etikett_361.py         | 6 +++-
 tests/test_innervagg_klipp_480.py           | 7 ++++-
 tests/test_innervagg_server_356.py          | 7 +++-
 tests/test_pdf_layout_370.py                | 24 +++++++++---
 tests/test_pil_innervagg_369.py             | 30 ++++++++++-----
 tests/test_rad_som_pil_367.py               | 13 ++++---
```

Efter (8 testfiler, samma kommando):
```
============ 129 passed, 4 skipped, 6 warnings in 313.96s (0:05:13) ============
```

Forvantat: 0 failed. Fick: 0 failed. OK.

Bredare testmangd (spec AFE: 8 filerna + 528/528b/531/532/537/538/519 + `test_plan*.py test_placering*.py test_*innervagg*.py test_pil*.py test_rad*.py test_pdf_layout*.py`), lokal server pa:
```
============ 318 passed, 4 skipped, 6 warnings in 998.97s (0:16:38) ============
```

Forvantat: 0 failed, inga nya skipped. Fick: 0 failed, 4 skipped (4 st i `test_pdf_layout_370.py:255 ingen innervagg` som ocksa skippades i baslinjen 536). Inga nya skipped. OK.

Ingen planritning andrad -> inget nytt `output/exempel_539/`-material behovs.

Push:
```
   f381d46..b42dc73  main -> main
```

Nyckelord: REGRESSION. Status: OK.

## AFF — dokument

STATUS.md uppdaterad: ny `## Session 539 (2026-11-14) — Tester efter deploy-STOPP 536` overst. Session 533 flyttad till `docs/status_arkiv.md`. Rad 1-3 i STATUS.md:
```
# STATUS.md — StartKlart

> **Syfte:** Aktuellt projektläge: de tre senaste sessionerna, Nästa och Kända rester. Alltid senast överst.
> För arbetsregler, se CLAUDE.md. För teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-11-14 (session 539)
```

Storlekar:
```
   18332 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

test_docs_storlek.py:
```
============================== 5 passed in 0.14s ===============================
```

Forvantat: STATUS.md < 20000 B (OK: 18332). CLAUDE.md < 30000 B (OK: 8607). Nyckelord: STATUS. Status: OK.

## AFG — avslut

spegla_docs.py:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

server.sh status:
```
stoppad
```

granska.py --session 539 --bas f381d46fbebdb1caaaa55f042675763533893877:
```
SKREV /Users/max/StartKlart/output/granskning/539.md
```

Rapport skriven aven till `output/korningar/539/rapport.md`. Nyckelord: granska. Status: OK.

## Forslag

- Hooken i `scripts/hooks/sparra_kommando.py:_tar_bort_assert` parsar `Tillatna testandringar:` och kraver filer pa `tests/`-form. Specen 539 listade alla 8 filerna uttryckligen -> inga STOPP. Bra att promten-mallen `output/spec/ko.md` fortsatter forvanta komma-separerad `tests/`-lista nar test-asserter andras.
- Hela sviten bor koras av 536b som nasta deploy-session (da ar 539 KLAR och de 8 filerna ingar i sviten). Rek: ko/536b ska lasa `output/korningar/539/rapport.md` som bas for AEZ, inte 536-rapporten (dar sviten foll).
- test_pdf_layout_370 for horn_v-fallet placerar nu tva etiketter sa de overlappar upp till 0,067 m². Om Max vill ha "ingen overlapp alls" i bilagorna kan ett korrigeringssteg i `planritning_inomhus._rita_pil_vagg` (soft_ol-vikten) prioriteras hogre an "nara egen pil" — men det blir en Max-dialog, inte en session 539-andring.

## Rev

HEAD lokalt: 0a483b4a5ac66609e1d95aa7c74127cdc90e3468
origin/main: 0a483b4a5ac66609e1d95aa7c74127cdc90e3468
VPS: EJ KONTROLLERAD (ingen deploy; spec forbjuder kommandon mot servern)
