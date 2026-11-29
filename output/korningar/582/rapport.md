# 582 — Testfloden via genomforingssteget + stegmatarens etiketter pa mobil

Spec: /Users/max/StartKlart/output/spec/582_floden_via_genomforing.md (2425 bytes).

## APR — andring

Status: OK

- git status / git log --oneline -3 fore andring:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

3d23578 Stegmatare: fasadsteget som fore 580, tester sex steg (581)
7a1d2ba Genomforingssteget: numrering, bredd, valt lage, gummiband (580)
18eb61a Genomforing i tak som eget steg (577)
```

- tests/test_rattning_425.py (`_ga_till_steg4_riktigt`): efter klick pa `#eld-btn-gen` nu wait pa `#eldp3g.active` + eval `eldStep3gNext()` fore wait pa `#eldp4f.active`:

```diff
     p.locator('#eld-btn-gen').click()
+    p.wait_for_selector('#eldp3g.active', state='visible', timeout=15000)
+    p.evaluate("() => { if (typeof eldStep3gNext === 'function') eldStep3gNext(); }")
     p.wait_for_selector('#eldp4f.active', state='visible', timeout=15000)
```

- tests/test_skorsten_nock_475.py (`_kor_till_fasadsteget`): `eldWizStep(4)` ersatt med `eldWizStep('g')` + `eldStep3gNext()`:

```diff
     p.wait_for_timeout(300)
-    p.evaluate("() => { eldWizStep(4); }")
+    p.evaluate("() => { eldWizStep('g'); }")
+    p.wait_for_timeout(300)
+    p.evaluate("() => { if (typeof eldStep3gNext === 'function') eldStep3gNext(); }")
     p.wait_for_timeout(3000)
```

- tests/test_genomforing_steg_577.py::test_h: `[1, 2, 3, 4, 5]` -> `[1, 2, 3, 4, 5, 6]` (fasadsteget visas alltid efter 581).
- tests/test_genomforing_steg_577.py: nytt test `test_l_wp_label_en_rad_och_ingen_horisontell_rullning_vid_375` — vid 375x812 har varje synlig `.wp-label` precis en rad (`getClientRects().length == 1`) och `document.documentElement.scrollWidth <= 375`. `offsetParent === null` filtrerar bort labels i andra wizards (rivning/kb/sol).

- static/css/main.css, `@media (max-width: 390px)`: wp-label `white-space: nowrap; display: none; word-break: normal; overflow-wrap: normal; font-size: 10px`; `wp-label.active { display: block }`. Inga ord bryts mitt i, ovriga steg visar bara siffra, aktiv etikett synlig under aktiv dot:

```diff
-  .wp-label { font-size: 9px; line-height: 1.15; white-space: normal; text-align: center; overflow-wrap: anywhere; }
+  .wp-label { font-size: 10px; line-height: 1.15; white-space: nowrap; text-align: center; overflow-wrap: normal; word-break: normal; display: none; }
+  .wp-label.active { display: block; }
```

- static/index.html: `?v=20261121d` -> `?v=20261121e` (11 forekomster).

- Skarmbild 375x812: `output/korningar/582/bilder/genomforing_375.png`. Stegmataren visar sex dots (1 2 3 [4] 5 6), dot 4 aktiv bla, dots 1-3 gronamarkta (done), 5-6 gra; endast etiketten "Genomforing" visas (under aktiv dot 4). Inga ord bryts mitt i. Ingen horisontell rullning.

Nyckelord APR: eldStep3gNext — OK.

## APS — tester, avslut

Status: AVVIKELSE (20 fel i full svit; forvantat 0; se nedan). Riktade filer OK.

- Server: `bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock KUNDFLODE=1`. MEJL_TRANSPORT=mock och KUNDFLODE=1 verifierat med `ps -E ... | grep MEJL_TRANSPORT/KUNDFLODE`:

```
MEJL_TRANSPORT=mock
KUNDFLODE=1
```

- Riktade tester (`tests/test_cacheversion_519.py tests/test_rattning_425.py tests/test_skorsten_nock_475.py tests/test_genomforing_steg_577.py tests/test_stegmatare_rokkanal.py tests/test_justeringar_376.py`), pytest-slutrad:

```
================== 33 passed, 5 warnings in 366.78s (0:06:06) ==================
```

- Sviten kord EN GANG via `bash scripts/k.sh bash scripts/svit.sh 582` (nohup & disown, PID-las ok). Fas-slutrader:

```
FAS A RESULTAT: passed=3993 failed=17 errors=0 skipped=11
FAS B1 RESULTAT: passed=71 failed=3 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=73 failed=3 errors=0 skipped=0
SVIT RESULTAT: passed=4066 failed=20 errors=0 skipped=11
SVIT STOPP: skipped=11 failed=20 errors=0
```

- Forvantat `SVIT RESULTAT: failed=0`, fick `failed=20`. Fel redovisas, inte rattade (per spec).

- Namngivna fail-tester (fran /tmp/svit_582.log.fasA, /tmp/svit_582.log.fasB1):

  Fas A (17):
  - test_frontend_eldstad_behavior.py::test_kh_c6_latt_utanpaliggande_synlig
  - test_frontend_eldstad_behavior.py::test_kh_c6_tung_invandig_synlig
  - test_frontend_eldstad_behavior.py::test_kh_c6_byte_tung_till_latt_dold
  - test_frontend_eldstad_behavior.py::test_kh_c6_manuellt_450kg_synlig
  - test_frontend_eldstad_behavior.py::test_kh_c6_reset_dold
  - test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock
  - test_frontend_eldstad_behavior.py::test_c3_0188_befintlig_ledtext_1_100
  - test_frontend_eldstad_behavior.py::test_c3_0115_utanpaliggande_fasad_synlig_och_kommunen_begar
  - test_frontend_eldstad_behavior.py::test_c3_0115_befintlig_fasad_synlig
  - test_frontend_eldstad_behavior.py::test_c3_0162_utanpaliggande_fasad_synlig_och_kommunen_begar
  - test_frontend_eldstad_behavior.py::test_c3_0162_befintlig_fasad_synlig
  - test_frontend_eldstad_behavior.py::test_c3_0117_befintlig_fasad_synlig_och_kommunen_begar
  - test_frontend_eldstad_behavior.py::test_c3_0117_utanpaliggande_fasad_synlig
  - test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
  - test_frontend_pilot_j4.py::test_pilot_synlig_1280_800
  - test_frontend_pilot_j4.py::test_pilot_synlig_390_844
  - test_frontend_klick.py::test_max_handlingar_tom_localstorage

  Fas B1 (3):
  - test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator
  - test_mejl_kund_541_playwright.py::test_iphone_steg5_via_riktigt_flode
  - test_mejl_kund_541_playwright.py::test_dator_steg5_via_riktigt_flode

- Kommentar (ej en rattning): 475::nvi_rad_...dator passerade i det riktade kornet med server igang innan sviten, men faller under fasB1-parallellismen. Se Forslag.

- Commit och push:

```
0b24f7c Tester via genomforingssteget, stegmatarens etiketter pa mobil (582)
3d23578 Stegmatare: fasadsteget som fore 580, tester sex steg (581)
7a1d2ba Genomforingssteget: numrering, bredd, valt lage, gummiband (580)

To https://github.com/MaxWallin/StartKlart.git
   3d23578..0b24f7c  main -> main
```

Nyckelord APS: SVIT RESULTAT — redovisad.

## Forslag

- Flera av Fas A-fallen (test_c3_* , test_kh_c6_*) handlar om att fasadsektionen eller KH-sektionen inte syns via `eldWizStep(2)`-shortcut. Efter att fasad-flytten i 580/581 flyttats runt kan dessa behova gå samma vag som 475: ga via `eldWizStep('g') -> eldStep3gNext` istallet for att forsoka ta sig till fasadpanelen direkt. Egen session for att nollstalla test_frontend_eldstad_behavior.py.
- test_pilot_synlig_*: texten pa pilot-bannern har andrats sedan testet skrevs — testet jamfor exakt mot gammal text. Uppdatera testets forvantade strang att matcha dagens kopia i index.html.
- test_max_handlingar_tom_localstorage: `#eld-montor-namn` finns men ar inte visible — formodligen fordi kundfloden flyttar montor-faltet. Egen session for att strukturera testet mot nya layouten.
- test_playwright_nvi_rad_fylls_med_taktackningen_dator kan vara flaky under fas B-parallellismen (gw2 vs gw0/1). Overvag att markera 475 som `pytest.mark.serial` eller lagga den i samma special-dela som 476 (`test_samtidighet_476`) som kors utan xdist.
- test_iphone_steg5_via_riktigt_flode / test_dator_steg5_via_riktigt_flode tar time out pa `#eldp4f.active`. Troligen samma orsak som 475-tester: flode via 'g'-steget saknas eller behover anpassas. Lagg i en egen session.

HEAD lokalt (main): 0b24f7c46d4740aef2a6ff3ee0ec1a1d286e9e95
origin/main (efter push): 0b24f7c46d4740aef2a6ff3ee0ec1a1d286e9e95

SAMLAT: STOPP
