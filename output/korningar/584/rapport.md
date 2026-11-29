# 584 \u2014 Svitfel efter genomforingssteget, del 2 + hel svit. Main, ingen deploy.

Spec: /Users/max/StartKlart/output/spec/584_svit_efter_577_del2.md (1501 bytes).

## APV \u2014 orsak och andring

Status: OK

- git status / git log --oneline -3 fore andring:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
---
694944f Svitfel efter genomforingssteget, del 1 (583)
0b24f7c Tester via genomforingssteget, stegmatarens etiketter pa mobil (582)
3d23578 Stegmatare: fasadsteget som fore 580, tester sex steg (581)
```

- Server: `bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock KUNDFLODE=1`. Env verifierat via `ps -E`:

```
MEJL_TRANSPORT=mock
KUNDFLODE=1
```

- Riktad korning av de tva filerna pa KUNDFLODE=1-server fore andring:

```
FAILED tests/test_mejl_kund_541_playwright.py::test_iphone_steg5_via_riktigt_flode
FAILED tests/test_mejl_kund_541_playwright.py::test_dator_steg5_via_riktigt_flode
2 failed, 7 passed in 201.14s (0:03:21)
```

- test_skorsten_nock_475.py gick gront i sekventiell korning (alla 3). Fas B1-fallet i 582 har redan ratt genomforingsflode (`eldWizStep('g')` + `eldStep3gNext()` sedan 582) \u2014 ingen andring pa testet, inga produkter i Fas B1 faller i den riktade korningen.

- Orsak per fallande test (Fas B1 i 582-sviten):

  | Test | fil:rad | Orsak | Kategori |
  |------|---------|-------|----------|
  | test_iphone_steg5_via_riktigt_flode | tests/test_mejl_kund_541_playwright.py:276 | Efter klick pa `#eld-btn-gen` landar wizarden i `#eldp3g.active` (KUNDFLODE-grenen i `eldStep3Next`, static/js/eldstad.js:2738-2740). Testet vantade direkt pa `#eldp4f.active` och fick timeout. Infort sedan 577/580 (genomforingssteget som eget steg). | **TEST** |
  | test_dator_steg5_via_riktigt_flode | tests/test_mejl_kund_541_playwright.py:276 | samma | **TEST** |

- Andring: `_driv_till_steg5` i tests/test_mejl_kund_541_playwright.py \u2014 efter klick pa `#eld-btn-gen` vantas pa `#eldp3g.active` och `eldStep3gNext()` evalueras, innan `#eldp4f.active` avvaktas. Ingen produktandring.

```diff
     p.locator('#eld-btn-gen').click()
+    p.wait_for_selector('#eldp3g.active', state='visible', timeout=15000)
+    p.evaluate("() => { if (typeof eldStep3gNext === 'function') eldStep3gNext(); }")
     p.wait_for_selector('#eldp4f.active', state='visible', timeout=30000)
```

- Verifikat mot samma KUNDFLODE=1-server:

```
tests/test_mejl_kund_541_playwright.py::test_iphone_sista_steget_knapp_syns PASSED
tests/test_mejl_kund_541_playwright.py::test_iphone_formular_och_kvitto PASSED
tests/test_mejl_kund_541_playwright.py::test_iphone_ogiltig_epost_visar_fel PASSED
tests/test_mejl_kund_541_playwright.py::test_dator_sista_steget_knapp_syns PASSED
tests/test_mejl_kund_541_playwright.py::test_iphone_steg5_via_riktigt_flode PASSED
tests/test_mejl_kund_541_playwright.py::test_dator_steg5_via_riktigt_flode PASSED
6 passed in 97.24s (0:01:37)
```

Nyckelord APV: kategori \u2014 redovisad per test (TEST, TEST).

## APW \u2014 tester, hel svit, avslut

Status: AVVIKELSE (1 fail; forvantat 0; test_etiketter_overlapp_362 \u2014 flaky enligt specen).

- Riktade filer (`tests/test_mejl_kund_541_playwright.py tests/test_skorsten_nock_475.py tests/test_genomforing_steg_577.py tests/test_frontend_eldstad_behavior.py`), mot KUNDFLODE=1-server, pytest-slutrad:

```
54 passed in 355.63s (0:05:55)
```

- Sviten kord EN GANG via `bash scripts/k.sh bash scripts/svit.sh 584` (nohup & disown, PID-las ok). Server stoppades fore svit-start sa Fas A startade mot en nystartad server (default KUNDFLODE=0) och Fas B mot KUNDFLODE=1 enligt svit.sh. Fas-slutrader:

```
FAS A RESULTAT: passed=4011 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4087 failed=1 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=1 errors=0
```

- Namngivet fail:

```
FAS A: tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_mitt_ingen_overlap
```

- Enligt specen: "test_etiketter_overlapp_362 far ga gront pa omkorning" \u2014 redovisat, ej rattat, ej omkort.

- Forvantat `SVIT RESULTAT: failed=0`, fick `failed=1` (flaky 362).

Nyckelord APW: SVIT RESULTAT \u2014 redovisad.

## Forslag

- Flakyhet i test_etiketter_overlapp_362::test_iphone_oinzoomat_mitt_ingen_overlap aterkommer. Egen session for att hitta grundorsaken (viewport/timing/zoomniva) eller markera testet `pytest.mark.flaky(reruns=1)` om Playwright-pluginet stodjer det, alternativt lagga det i en seriell dela som test_samtidighet_476.
- 582 Forslag 1 (`svit.sh` ska alltid stoppa och starta om servern med rena env fore Fas A) kvarstar. 583 tog hand om 17 frontend-fail som orsakades av att svit.sh korde Fas A mot KUNDFLODE=1. Denna svit var tvungen att stoppa servern innan svit-start; detta borde ske inuti svit.sh.
- test_mejl_kund_541_playwright.py::test_iphone_sista_steget_knapp_syns och ovriga tester i filen manipulerar DOM direkt (`#eldp4`.className=active, `#eld-zip-link.classList.remove('hidden')`) istallet for att driva flodet. Efter denna session finns `_driv_till_steg5` som driver riktigt flode \u2014 overvag att migrera de andra testerna till samma hjalpfunktion.

HEAD lokalt (main): f90089d4ef52566b4db2d163161a2a0b5d675576
origin/main (efter push): f90089d4ef52566b4db2d163161a2a0b5d675576

SAMLAT: STOPP
