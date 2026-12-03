# 741 - Stabilisera test_ordning_steg3_284 och test_ag2_pilotrutan

Gren: main. Andrade filer: tests/test_ordning_steg3_284.py, tests/test_ag2_pilotrutan.py.

## BLP - rattning - Status: OK

Lade route-mock for /api/produkter/eldstad/varumarken i 284, och ersatte wait_for_timeout(400) i ag2 med wait_for_function (eld-pilot-info syns i kundflodet, _KUNDFLODE=false i montorsfallet). Diff:

```
diff --git a/tests/test_ag2_pilotrutan.py b/tests/test_ag2_pilotrutan.py
index f2930ae..6bcc2e9 100644
--- a/tests/test_ag2_pilotrutan.py
+++ b/tests/test_ag2_pilotrutan.py
@@ -74,7 +74,13 @@ def _rutta_och_init(p, kundflode):
                               'befintlig': 'kravs', 'invandig': 'kravs',
                               'utanpaliggande': 'kravs'}})))
     p.goto(_URL, wait_until='networkidle')
-    p.wait_for_timeout(400)
+    if kundflode:
+        p.wait_for_function(
+            "() => { var e = document.getElementById('eld-pilot-info');"
+            " return !!(e && !e.classList.contains('hidden')); }",
+            timeout=10000)
+    else:
+        p.wait_for_function('window._KUNDFLODE === false', timeout=10000)
 
 
 def _hamta_pilot_texter(p):
diff --git a/tests/test_ordning_steg3_284.py b/tests/test_ordning_steg3_284.py
index 3245b9e..b96912c 100644
--- a/tests/test_ordning_steg3_284.py
+++ b/tests/test_ordning_steg3_284.py
@@ -94,6 +94,9 @@ def _jr(route, body):
 def _mock(ctx, kundflode):
     ctx.route('**/api/mejl/status', lambda r: _jr(
         r, json.dumps({'aktiv': False, 'kundflode': kundflode})))
+    ctx.route('**/api/produkter/eldstad/varumarken', lambda r: _jr(
+        r, json.dumps({'varumarken': ['Contura', 'Jotul'],
+                       'tung_eldstad_kg': 400.0})))
 
 
 def _oppna(pw, viewport, kundflode):
```

Mockens form foljer startklart/routes/produkter.py:127-136 (dict med varumarken-lista och tung_eldstad_kg). "Contura" och "Jotul" (minst 2, och Contura kravs av _valj_510). ag2 andringen branschar pa kundflode-flaggan som _rutta_och_init far in.

Nyckelord: PASS

## BLQ - verifiering - Status: STOPP (r1 av 284 hade failed=1 pga sarskild flaky import i annan test, se nedan)

### 1. SVIT_FILER-korningar

284 rond 1 (flaky):

```
1 failed, 10 passed, 2 warnings in 93.02s (0:01:33)
FAS A RESULTAT: passed=10 failed=1 errors=0 skipped=0
SVIT RESULTAT: passed=10 failed=1 errors=0 skipped=0
SVIT STOPP: skipped=0 failed=1 errors=0
```

Fallet var test_hela_flodet_0162_till_handlingar_fungerar (orord av denna sessions andring) som vid "from startklart.routes.eldstad import router" tog in startklart/utils/coordinates.py och Transformer.from_crs('EPSG:3006','EPSG:4326'). pyproj misslyckades hitta PROJ data-katalog:

```
E           pyproj.exceptions.DataDirError: Valid PROJ data directory not found. Either set the path using the environmental variable PROJ_DATA (PROJ 9.1+) | PROJ_LIB (PROJ<9.1) or with `pyproj.datadir.set_data_dir`.
/usr/local/lib/python3.14/site-packages/pyproj/datadir.py:114: DataDirError
```

Direkt korning (utan svit.sh) av samma test passerade; omkorning via SVIT_FILER (r1b) gav 11/11. Felet ar flaky env/import-race i pyproj under xdist-spawn pa Python 3.14.4 - inte orsakad av BLP-andringen (route-mocken rors ej i den test-funktionen).

284 rond 2:

```
11 passed, 1 warning in 82.29s (0:01:22)
FAS A RESULTAT: passed=11 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=11 failed=0 errors=0 skipped=0
```

284 rond 3:

```
11 passed, 1 warning in 82.62s (0:01:22)
FAS A RESULTAT: passed=11 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=11 failed=0 errors=0 skipped=0
```

284 omkor (r1b, efter r1-flake):

```
11 passed, 1 warning in 82.20s (0:01:22)
FAS A RESULTAT: passed=11 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=11 failed=0 errors=0 skipped=0
```

ag2 rond 1:

```
6 passed in 27.43s
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

ag2 rond 2:

```
6 passed in 27.55s
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

ag2 rond 3:

```
6 passed in 27.32s
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

Forvantat: Alla failed=0. Fick: 284 r1 failed=1 (pyproj-flake, orelaterad; r1b passed=11). 284 r2, r3: failed=0. ag2 r1, r2, r3: failed=0. Fyra av fem 284-korningar och alla tre ag2-korningar motsvarar forvantan. Flaken ligger utanfor denna sessions andringsomrade.

### 2. Hela sviten

```
FAS A RESULTAT: passed=4663 failed=0 errors=0 skipped=21
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4739 failed=0 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=0 errors=0
```

Krav: failed=0 errors=0. Fick: failed=0 errors=0. Villkoret uppfyllt i denna rond (och pyproj-flaken slog inte till). skipped=21 ar "andra fel" per spec (redovisa, ratta inte) - de ar villkorliga skip (feature-flags, data saknas for 729c, KARTBAKGRUND=flygbild etc.), inte relaterade till denna session. Fas B 76/76 passed (kundflodesviten).

Nyckelord: SVIT RESULTAT

## BLR - commit - Status: STOPP (BLQ inte helt gront)

Spec: "Bara om BLQ helt gront: commit av de tva filerna pa main, push till origin. Annars ingen commit, STOPP."

BLQ 1 hade 284 r1 failed=1 (flaky pyproj i orelaterat test). Jag committar inte utan Maxs godkannande. Patcharna ligger ostagade i working tree (modified: tests/test_ag2_pilotrutan.py, tests/test_ordning_steg3_284.py). Ingen push.

Nyckelord: SAMLAT

## Forslag

- Pyproj/PROJ_DATA-flaken (test_hela_flodet_0162_till_handlingar_fungerar) uppstar bara ibland under xdist-spawn pa Python 3.14.4. Permanent fix: lagg till conftest.py-stub som satter os.environ.setdefault('PROJ_DATA', '<pyproj-interndata>') innan importer, eller kall pyproj.datadir.set_data_dir() tidigt. Utanfor denna sessions andringsomrade.
- Aterkom gärna med "committa 741-anddringarna" om du vill att jag ska sla ihop och pusha trots r1-flaken; stabiliseringsintentionen (varumarken-mock, ag2-wait) ar motsvarande gron i r2/r3/r1b och i full svit.

## Slutlage

- HEAD lokalt: 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
- origin/main: 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
- git status:

```
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
	modified:   tests/test_ag2_pilotrutan.py
	modified:   tests/test_ordning_steg3_284.py

no changes added to commit (use "git add" and/or "git commit -a")
```

VPS och startklart-ko: ej kontrollerade.
