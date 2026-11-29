# 583 — Svitfel efter genomforingssteget, del 1 (frontend-testerna). Main, ingen deploy.

Spec: /Users/max/StartKlart/output/spec/583_svit_efter_577_del1.md (1817 bytes).

## APT — orsak och andring

Status: OK

- git status / git log --oneline -3 fore andring:

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
---
0b24f7c Tester via genomforingssteget, stegmatarens etiketter pa mobil (582)
3d23578 Stegmatare: fasadsteget som fore 580, tester sex steg (581)
7a1d2ba Genomforingssteget: numrering, bredd, valt lage, gummiband (580)
```

- Server: `bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock`. Env verifierat:

```
MEJL_TRANSPORT=mock
```

- Individuell korning av de tre testfilerna mot MEJL_TRANSPORT=mock (ingen KUNDFLODE): alla gick. Pytest-slutrader:

```
tests/test_frontend_eldstad_behavior.py: 32 passed in 35.47s
tests/test_frontend_pilot_j4.py: 3 passed in 37.69s
tests/test_frontend_klick.py: 2 passed in 31.76s
```

- Rotorsak till svitfelen i 582 (SVIT 4066/20): Session 582 lamnade kvar servern med `KUNDFLODE=1` fore svit-kornig. svit.sh `if ! halsa; then ... bash scripts/server.sh start` startar bara servern om den ar ned — sa Fas A kordes mot ett `KUNDFLODE=1`-server istallet for defaultet `KUNDFLODE=0`. Verifierat genom att starta om servern med `KUNDFLODE=1` och kora samma tre filer — exakt 17 fail matchar 582-rapporten:

```
FAILED tests/test_frontend_eldstad_behavior.py::test_kh_c6_latt_utanpaliggande_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_kh_c6_tung_invandig_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_kh_c6_byte_tung_till_latt_dold
FAILED tests/test_frontend_eldstad_behavior.py::test_kh_c6_manuellt_450kg_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_kh_c6_reset_dold
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0188_befintlig_ledtext_1_100
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0115_utanpaliggande_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0115_befintlig_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0162_utanpaliggande_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0162_befintlig_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0117_befintlig_fasad_synlig_och_kommunen_begar
FAILED tests/test_frontend_eldstad_behavior.py::test_c3_0117_utanpaliggande_fasad_synlig
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
FAILED tests/test_frontend_pilot_j4.py::test_pilot_synlig_1280_800
FAILED tests/test_frontend_pilot_j4.py::test_pilot_synlig_390_844
FAILED tests/test_frontend_klick.py::test_max_handlingar_tom_localstorage
17 failed, 20 passed in 156.73s
```

- Per test — orsak och kategori (orsak ligger i commits fore 577: `eldUpdateKonstruktionshandling` doljer KH vid `_KUNDFLODE === true` static/js/eldstad.js:466; `eldUpdateRokkanal` doljer `#eld-fasad-upload-sec` vid kundflode static/js/eldstad.js:435-444; `eldKundflodeApplyFalt` doljer `#eld-montor-kontakt-wrap` vid kundflode static/js/eldstad.js:3660; `eldKundflodeSidtexter` skriver over `#pilot-info` text vid kundflode static/js/eldstad.js:16-45). Kategori for alla 17: **TEST** — testerna skrevs for installatorsflodet (KUNDFLODE=0) och falldes av serverstate-lacka (KUNDFLODE=1). Ingen regression i produkten, ingen anknytning till 577/580/581/582.

  | Test | Orsak | Kategori | Atgard |
  |------|-------|----------|--------|
  | test_kh_c6_latt_utanpaliggande_synlig | KH doljs vid kundflode (eldstad.js:466) | test | route mock `kundflode: false` i modul-fixtur |
  | test_kh_c6_tung_invandig_synlig | KH doljs vid kundflode | test | samma |
  | test_kh_c6_byte_tung_till_latt_dold | KH doljs vid kundflode | test | samma |
  | test_kh_c6_manuellt_450kg_synlig | KH doljs vid kundflode | test | samma |
  | test_kh_c6_reset_dold | KH doljs vid kundflode | test | samma |
  | test_c3_0160_invandig_ledtext_nock | `#eld-fasad-upload-sec` doljs vid kundflode (eldstad.js:438) | test | samma |
  | test_c3_0188_befintlig_ledtext_1_100 | samma | test | samma |
  | test_c3_0115_utanpaliggande_fasad_synlig_och_kommunen_begar | samma | test | samma |
  | test_c3_0115_befintlig_fasad_synlig | samma | test | samma |
  | test_c3_0162_utanpaliggande_fasad_synlig_och_kommunen_begar | samma | test | samma |
  | test_c3_0162_befintlig_fasad_synlig | samma | test | samma |
  | test_c3_0117_befintlig_fasad_synlig_och_kommunen_begar | samma | test | samma |
  | test_c3_0117_utanpaliggande_fasad_synlig | samma | test | samma |
  | test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar | `#eld-bygg-grid .seg-btn` inte visible — flodet forandras av kundflode | test | samma |
  | test_pilot_synlig_1280_800 | `#pilot-info` text skrivs over (eldstad.js:16-45) | test | route mock `kundflode: false` per browser-context |
  | test_pilot_synlig_390_844 | samma | test | samma |
  | test_max_handlingar_tom_localstorage | `#eld-montor-kontakt-wrap` doljs vid kundflode (eldstad.js:3660) | test | route mock per browser-context |

- Andring (minimalt): lagt till `ctx.route('**/api/mejl/status', ...)` som returnerar `{"kundflode": false}` fore `page.goto` i de tre filerna. Ingen andring av produktens js/css. Ingen `?v=`-bump (ingen js/css andrad).

```diff
+ tests/test_frontend_eldstad_behavior.py: +3 rader (fixture `page`)
+ tests/test_frontend_pilot_j4.py: +3 rader (`_kolla_pilot`)
+ tests/test_frontend_klick.py: +6 rader (bagge testerna)
```

- Verifierat med `KUNDFLODE=1`-server efter andring:

```
tests/test_frontend_eldstad_behavior.py ................................ [ 86%]
tests/test_frontend_pilot_j4.py ...                                      [ 94%]
tests/test_frontend_klick.py ..                                          [100%]
37 passed in 106.64s (0:01:46)
```

Nyckelord APT: kategori — redovisad per test.

## APU — tester, avslut

Status: OK

- Server tillbaks till default: `bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock`. Env:

```
MEJL_TRANSPORT=mock
```

- Pytest `tests/test_frontend_eldstad_behavior.py tests/test_frontend_pilot_j4.py tests/test_frontend_klick.py tests/test_genomforing_steg_577.py tests/test_stegmatare_rokkanal.py tests/test_justeringar_376.py tests/test_cacheversion_519.py`:

```
tests/test_frontend_eldstad_behavior.py ................................ [ 53%]
                                                                         [ 53%]
tests/test_frontend_pilot_j4.py ...                                      [ 58%]
tests/test_frontend_klick.py ..                                          [ 61%]
tests/test_genomforing_steg_577.py .............                         [ 83%]
tests/test_stegmatare_rokkanal.py ..                                     [ 86%]
tests/test_justeringar_376.py ......                                     [ 96%]
tests/test_cacheversion_519.py ..                                        [100%]
================== 60 passed, 5 warnings in 342.53s (0:05:42) ==================
```

- HELA SVITEN KORDES INTE.

- Commit och push:

```
[main 694944f] Svitfel efter genomforingssteget, del 1 (583)
To https://github.com/MaxWallin/StartKlart.git
   0b24f7c..694944f  main -> main
```

Nyckelord APU: SAMLAT — nedan.

## Forslag

- Rotorsak till svitfelen var serverstate-lacka mellan sessioner. svit.sh `if ! halsa; then start` tar inte hand om fel `KUNDFLODE`. Overvag att `svit.sh` alltid stoppar och startar om servern med rena env for Fas A (och sen med `KUNDFLODE=1` for Fas B), istallet for att lita pa pre-existing server.
- Andrade `_FORVANTAT` i test_pilot_j4 ej — testet bevakar installatorsflodets pilottext som ska finnas kvar. Alternativt kan 390_844-varianten ocksa jamfora kundflodestexten mot `#eld-pilot-info` i egen test, men det ar en annan session.
- Fas B-felen i 582 (test_skorsten_nock_475, test_mejl_kund_541_playwright) ar fortfarande kvar och hor till en annan session (fas B parallellism + kundflode-steg via 'g').

HEAD lokalt (main): 694944f09f07986cf95fec783bead34faf2a009b
origin/main (efter push): 694944f09f07986cf95fec783bead34faf2a009b

SAMLAT: OK
