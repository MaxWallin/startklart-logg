# Rapport session 715 - Tester utan hardkodad /Users/max-sokvag

## BIT - andring

Status: OK

Steg 1: grep -n '/Users/max' pa de fyra filerna.

```
/Users/max/StartKlart/tests/test_fasadvarning_varfor_589.py:4:Spec /Users/max/StartKlart/output/spec/589_fasadvarning_varfor.md:
/Users/max/StartKlart/tests/test_mejl_d3.py:97:        cwd='/Users/max/startklart',
/Users/max/StartKlart/tests/test_mejl_d3.py:108:        cwd='/Users/max/startklart',
/Users/max/StartKlart/tests/test_beteckning_format.py:6:_GPKG = '/Users/max/StartKlart/data/fi_0162/fastighetsindelning_kn0162.gpkg'
/Users/max/StartKlart/tests/test_entreprenor_bara_namn_591.py:4:Spec /Users/max/StartKlart/output/spec/591_entreprenor_bara_namn.md:
```

Steg 2: andringar.

- test_beteckning_format.py:6 - sokvagsrad, andrad till portabelt uttryck med `os.path` (`os` redan importerat).
- test_mejl_d3.py:97, 108 - sokvagsrader (`cwd=...`), andrade till portabla uttryck med `os.path`.
- test_fasadvarning_varfor_589.py:4 - AVVIKELSE: traffen ar i modulens docstring ("Spec /Users/max/StartKlart/output/spec/589_fasadvarning_varfor.md:"), inte en sokvagsrad som kors. Andras inte (okand struktur enligt spec). Testet har ingen runtime-sokvag till /Users/max.
- test_entreprenor_bara_namn_591.py:4 - AVVIKELSE: samma skal som ovan (docstring-referens, inte runtime-sokvag).

Steg 3: git diff.

```
diff --git a/tests/test_beteckning_format.py b/tests/test_beteckning_format.py
index 8a07439..e0ee4a6 100644
--- a/tests/test_beteckning_format.py
+++ b/tests/test_beteckning_format.py
@@ -3,7 +3,7 @@
 import os
 import pytest
 
-_GPKG = '/Users/max/StartKlart/data/fi_0162/fastighetsindelning_kn0162.gpkg'
+_GPKG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'fi_0162', 'fastighetsindelning_kn0162.gpkg')
 
 
 def test_menja_6_hittad_med_tomt_block():
diff --git a/tests/test_mejl_d3.py b/tests/test_mejl_d3.py
index ab77a06..785f59b 100644
--- a/tests/test_mejl_d3.py
+++ b/tests/test_mejl_d3.py
@@ -94,7 +94,7 @@ def test_rensa_mejl_dry_run_skriver_inget(tmp_path):
         capture_output=True, text=True,
         env={**os.environ, 'STORAGE_BACKEND': 'local',
              'LM_CLIENT_ID': 'dummy', 'LM_CLIENT_SECRET': 'dummy'},
-        cwd='/Users/max/startklart',
+        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
     )
     assert result.returncode in (0, 1)
 
@@ -105,6 +105,6 @@ def test_rensa_mejl_fel_bekrafta_avbryter(tmp_path):
         capture_output=True, text=True,
         env={**os.environ, 'STORAGE_BACKEND': 'local',
              'LM_CLIENT_ID': 'dummy', 'LM_CLIENT_SECRET': 'dummy'},
-        cwd='/Users/max/startklart',
+        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
     )
     assert result.returncode in (0, 1, 2)
```

Nyckelord: Users

## BIU - tester och commit

Status: OK

Steg 1: pytest pa de fyra filerna.

```
.....ss.....................s                                            [100%]
=============================== warnings summary ===============================
../../../usr/local/lib/python3.14/site-packages/fastapi/testclient.py:1
  /usr/local/lib/python3.14/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
26 passed, 3 skipped, 1 warning in 10.94s
```

Pytest-slutrad: `26 passed, 3 skipped, 1 warning in 10.94s`.

Steg 2: grep -rn '/Users/max' tests/ --include=*.py.

```
/Users/max/StartKlart/tests//test_fasadvarning_varfor_589.py:4:Spec /Users/max/StartKlart/output/spec/589_fasadvarning_varfor.md:
/Users/max/StartKlart/tests//test_entreprenor_bara_namn_591.py:4:Spec /Users/max/StartKlart/output/spec/591_entreprenor_bara_namn.md:
```

Kvarvarande ar bara docstring-referenser i 589 och 591 (AVVIKELSE enligt BIT). I test_mejl_d3.py och test_beteckning_format.py: 0 traffar. Forvantat enligt spec: 0 i de fyra filerna. Forvantat 0 i runtime-sokvagar OK; docstring-traffar kvarstar som AVVIKELSE.

Steg 3: commit och push.

```
[main 6648d08] Ko 715: tester utan hardkodad /Users/max-sokvag (ko-servern)
 2 files changed, 3 insertions(+), 3 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   8648e8f..6648d08  main -> main
```

Nyckelord: SAMLAT

## Forslag

- Docstring-referenserna i tests/test_fasadvarning_varfor_589.py:4 och tests/test_entreprenor_bara_namn_591.py:4 ar inte runtime-sokvagar och orsakar inga fel, men de dyker upp i framtida grep. Om Max vill, kan de bytas i en kommande session till relativ path (t.ex. `output/spec/589_fasadvarning_varfor.md`) for att helt eliminera traffarna.
- Produktionens VPS ar inte kontrollerad i denna session (enligt instruktion).

## HEAD

- HEAD main lokalt: 6648d08355314ef5ae5222f13daa190ae88de396
- origin/main: 6648d08355314ef5ae5222f13daa190ae88de396
- VPS ej kontrollerad.
- git status: working tree clean.
