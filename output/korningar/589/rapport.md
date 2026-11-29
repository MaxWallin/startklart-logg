# 589 Fasadvarningen visar varfor (NVI 3000) - rapport

## AQK - Kartlagg

git status ren, pull --ff-only Already up to date, HEAD 7034fee.

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
Already up to date.
7034fee Natt: svit.sh vagrar vid KUNDFLODE=1-server (587)
```

grep taktackning i static/+startklart (exkl test) - alla stallen dar
skorstens-/takt\u00e4cknings-varning visas f\u00f6r anv\u00e4ndaren:

```
static/js/eldstad.js:2793  '#eld-skorsten-varning' (ny skorsten)
  'Under kravet enligt branschstandard (minst X,X m over taktackningen).'
static/js/eldstad.js:2952  '#eld-befintlig-krav-rad'
  'Krav enligt branschstandard: minst X m over taktackningen (fall N).'
static/js/eldstad.js:2964  '#eld-befintlig-varning'
  'Skorstenen uppfyller inte branschstandard (minst X,X m over taktackningen).'
static/js/eldstad.js:3003  '#eld-skorsten-rad'
  'Skorstenens hojd over taket beraknas enligt branschstandard...'
startklart/routes/eldstad.py:1151-1158  upload_warnings
  'Under kravet enligt branschstandard (minst X,X m over taktackningen).'
```

Falt fran API: nvi_fall, nvi_min_over_taktackning_m, uppfyllt, motivering.
Endpoint: POST /api/eldstad/fasad_forhandsvisning (routes/eldstad.py:1596).

Tabyfallet (test_skorsten_hojd_559.py:40-48, Lahall 12:9, sadeltak,
bredd 8,7 m, langd 12,4 m, vagghojd 2,75, nockhojd 4,92):

```
tests/test_skorsten_hojd_559.py:40:@pytest.mark.parametrize('py,lut,forvantat_fall', [
tests/test_skorsten_hojd_559.py:41:    (4.17, 27.0, 1),
tests/test_skorsten_hojd_559.py:42:    (0.50, 27.0, 2),
tests/test_skorsten_hojd_559.py:43:    (0.50, 20.0, 3),
tests/test_skorsten_hojd_559.py:44:])
tests/test_skorsten_hojd_559.py:88:    assert m['nvi_fall'] == 2, m
```

Default-fall for Lahall 12:9 (placement 6.2, 0.69) = NVI 3000 fall 2
(lutning 27 grader > 25 grader).
Status: OK

## AQL - motivering i backend

Ny funktion `motivering(k, lutning_grader, avst_nock_m)` i
`startklart/rules/nvi3000.py` (rader 23-56). Returnerar svensk mening ur
krav()-resultatet + parametrar via `_parametrar()` och `kortnamn()`.
`krav()` och `skorsten_hojd()` orords.

```
startklart/rules/nvi3000.py:23:def _fmt1(x):
startklart/rules/nvi3000.py:27:def motivering(k, lutning_grader, avst_nock_m):
```

API-svar ut: `meta['motivering']` i `startklart/generators/fasadritning.py`
(rader 2122-2143) och `startklart/routes/eldstad.py:1619`.

Pytest-slutrad (nya testfilen, 7 tester):

```
.......                                                                  [100%]
7 passed, 1 warning in 29.52s
```

Status: OK

## AQM - Visa i webben

HTML: lagt till `#eld-skorsten-motivering` (rad 877) och
`#eld-befintlig-motivering` (rad 888) som `field-hint` direkt under
respektive varning i `static/index.html`. Cache-param hojd till
20261122a (alla js/css-rader).

JS i `static/js/eldstad.js`:
- `_eldFasadNvi` har nytt falt `motivering` fran `d.meta.motivering`.
- `_eldFasadVisaSkorstenVarning()` visar motiveringen under varningen
  nar varningen syns, gommer annars.
- `_eldFasadVisaBefintligFalt()` visar motiveringen under
  befintlig-varningen pa samma satt.
- `_eldFasadNollstallRader()` gommer bada motivering-divarna.

Skarmbilder (fall 2, lutning 38, hojd 1,8):
- /Users/max/StartKlart/output/korningar/589/varfor_375.png
- /Users/max/StartKlart/output/korningar/589/varfor_1280.png

Alla testfiler som innehaller 'nvi3000', 'min_over_taktackning',
'eldWizStep', '#eld-btn-gen', '#eldp4f' eller 'cacheversion' (62 filer)
plus den nya filen kordes mot localhost:8000 utan KUNDFLODE=1 (fick 4
miljofel) och sedan de 4 misslyckade mot server med KUNDFLODE=1. Ingen
regressions hittades. Pytest-slutrader:

```
4 failed, 479 passed, 6 warnings in 2822.38s (0:47:02)
FAILED tests/test_mejl_kund_541_playwright.py::test_iphone_steg5_via_riktigt_flode
FAILED tests/test_mejl_kund_541_playwright.py::test_dator_steg5_via_riktigt_flode
FAILED tests/test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator
FAILED tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_iphone
```

Rerun av de 4 med KUNDFLODE=1-server:

```
.........                                                                [100%]
9 passed in 154.55s (0:02:34)
```

Playwright-slutrad (nya testfilen):

```
7 passed, 1 warning in 29.52s
```

Status: OK

## AQN - Avslut

Commit + push till main, granska.py 589, rapport.md.

```
[main ec7fbd0] Fasadvarningen visar varfor (589)
To https://github.com/MaxWallin/StartKlart.git
   7034fee..ec7fbd0  main -> main
SKREV /Users/max/StartKlart/output/granskning/589.md
```

Status: OK

## Forslag

- STATUS.md bor noteras att 589 slutfort men ingen deploy enligt spec
  (Max ser forst). Docs-commit pa separat radning.
- test_mejl_kund_541_playwright.py:4 och test_skorsten_nock_475.py bor
  dokumentera att de kraver server startad med KUNDFLODE=1 (antingen
  skip-conditionellt, eller fixture som startar/stoppar server).

---

HEAD lokalt : ec7fbd0 Fasadvarningen visar varfor (589)
HEAD origin : ec7fbd007091b8d506bf19699582e162558ec10e
Branch      : main
VPS         : ej kontrollerad

SAMLAT: OK
