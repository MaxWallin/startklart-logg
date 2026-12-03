# 741b - Commit + push av 741:s tva testandringar

Spec: output/spec/741b_commit_stabila.md (899 bytes, verifierat).

## BLV - commit - Status: OK

### 1. diff --stat visar exakt de tva filerna

```
 tests/test_ag2_pilotrutan.py    | 8 +++++++-
 tests/test_ordning_steg3_284.py | 3 +++
 2 files changed, 10 insertions(+), 1 deletion(-)
```

Otrackad logs/server.pid (tillaten per spec). Inga andra andrade filer.

### 2. Diff identisk med 741 BLP-diffen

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

Byte-identisk med rapport.md rad 10-42 i 741 (BLP). Forvantat lika, fick lika.

### 3. Svit SVIT_FILER=tests/test_ag2_pilotrutan.py (en gang)

Pytest-slutrad:

```
6 passed in 27.66s
```

Svit-slutrader:

```
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

Forvantat failed=0, fick failed=0.

### 4. git add + commit + push

add tests/test_ag2_pilotrutan.py tests/test_ordning_steg3_284.py (ingen output).

commit:

```
[main 9487b52] Ko 741: stabilisera test 284 (mocka varumarken) och ag2 (vanta pa eld-pilot-info)
 2 files changed, 10 insertions(+), 1 deletion(-)
```

push:

```
To https://github.com/MaxWallin/StartKlart.git
   74a04cd..9487b52  main -> main
```

Nyckelord: SAMLAT

## Forslag

- Pyproj/PROJ_DATA-flaken (test_hela_flodet_0162_till_handlingar_fungerar vid xdist-spawn pa Python 3.14.4) kvarstar som 741:s forslag anger. Lampligt att ta i egen ko: lagg till conftest.py-stub som satter os.environ.setdefault('PROJ_DATA', ...) eller kalla pyproj.datadir.set_data_dir() tidigt.

## Slutlage

- HEAD lokalt: 9487b5249cc35c78341aedd1d9df3e35b5e4bfbe
- origin/main: 9487b5249cc35c78341aedd1d9df3e35b5e4bfbe
- git status:

```
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	logs/server.pid

nothing added to commit but untracked files present (use "git add" to track)
```

VPS och startklart-ko: ej kontrollerade.
