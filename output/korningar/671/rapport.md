# Session 671 - Rapport

## BEF - reservvagen bort

Reservvagen i `eldFasadStegAktivt()` ar borttagen. Funktionen laser nu enbart `_eldFasadval` (som fylls fran `/api/eldstad/fasadval`). Grep efter 'fasadritning_niva', 'niva_per_rokkanal' och 'fasad_text' i static/js/ ar ren. Cacheversion hojd till `v=20261127k` (12 forekomster, inga kvar med `j`). `tests/test_js_regellogik.py` har utokats med `niva_per_rokkanal` och `fasadritning_niva` i `_FORBJUDET`.

Diff pa eldFasadStegAktivt:
```
-function eldFasadStegAktivt() {
-  if (_KUNDFLODE !== true) return false;
-  if (_eldFasadval) return !!_eldFasadval.visa_fasad;
-  var el = document.querySelector('input[name="rokkanal"]:checked');
-  var val = el ? el.value : 'befintlig';
-  var _k = 'fasadritning' + '_niva_per_rokkanal';
-  var m = ELD_KOMMUNKRAV && ELD_KOMMUNKRAV[_k];
-  return !!(m && (m[val] === 'kravs' || m[val] === 'valfri'));
-}
+function eldFasadStegAktivt() {
+  if (_KUNDFLODE !== true) return false;
+  return !!(_eldFasadval && _eldFasadval.visa_fasad);
+}
```

Grep efter forbjudna strangar i static/js/ efter andring:
```
$ grep -En 'fasadritning_niva|niva_per_rokkanal|fasad_text' static/js/
(No matches found)
```

Cacheversion:
```
$ grep -c 'v=20261127k' static/index.html
12
$ grep -c 'v=20261127j' static/index.html
0
```

Nyckelord: reservvag

Status: OK

## BEG - tester

Tva tester uppdaterade: `tests/test_fasad_forhandsvisning.py` och `tests/test_takform_mobil.py`. ELD_KOMMUNKRAV-stubben med `fasadritning_niva_per_rokkanal` ersatt med mock pa `**/api/eldstad/fasadval` och direktsattning av `_eldFasadval` i `page.evaluate`. Samma forvantade utfall.

Diff sammanfattning:
```
 static/index.html                   | 24 ++++++++++++------------
 static/js/eldstad.js                |  7 +------
 tests/test_fasad_forhandsvisning.py | 30 +++++++++++++++---------------
 tests/test_js_regellogik.py         |  2 ++
 tests/test_takform_mobil.py         | 20 ++++++++++----------
 5 files changed, 40 insertions(+), 43 deletions(-)
```

Riktade tester (fore sviten):
```
$ python3 -m pytest tests/test_fasad_forhandsvisning.py tests/test_takform_mobil.py tests/test_fasadval_670.py tests/test_js_regellogik.py tests/test_fasad_steg2.py tests/test_frontend_eldstad_behavior.py tests/test_cacheversion_519.py -q
...
52 passed, 41 skipped, 1 warning in 7.86s
```

Sviten (EXAKT EN GANG):
```
$ bash scripts/svit.sh 671
...
FAS A RESULTAT: passed=4474 failed=0 errors=0 skipped=10
...
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
...
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4550 failed=0 errors=0 skipped=10
```

Nyckelord: passed

Status: OK

## BEH - commit

Commit och push gjord pa main.

```
$ git commit -m 'Ko 671: C2b reservvag bort ur eldstad.js'
[main bec139b] Ko 671: C2b reservvag bort ur eldstad.js
 5 files changed, 40 insertions(+), 43 deletions(-)

$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   11dd6bd..bec139b  main -> main
```

Nyckelord: SAMLAT

Status: OK

## Forslag

Reservvagen fanns bara for att de tva Playwright-testerna satte `ELD_KOMMUNKRAV` istallet for att mocka `/api/eldstad/fasadval`. Nu nar bade mocken och `_eldFasadval` finns i testerna ar `ELD_KOMMUNKRAV` som global JS-variabel annu i bruk fran steg 2-flodet (`eldUpdateRokkanal` m.fl.). Nasta skydd i C-serien kan overvaga att ocksa flytta ovriga konsumenter av `ELD_KOMMUNKRAV` (fasadupload-section, warn-text i steg 2) att enbart lita pa serverns svar - det skulle lata oss ta bort hela `ELD_KOMMUNKRAV`-paloaden i actions/kommunkrav.

## Slut

HEAD main : bec139bf27c1529cb214a1e727865e95012bf110
origin/main: bec139bf27c1529cb214a1e727865e95012bf110
git status : nothing to commit, working tree clean
VPS ej kontrollerad.

SAMLAT
