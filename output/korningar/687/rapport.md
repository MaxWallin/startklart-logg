# Session 687 - rapport

## BGC - kod
Status: OK

Anrop till `_parse_genomforing` i startklart/routes/eldstad.py och vilka placement-varden som fanns i varje anropare:

```
395:def _parse_genomforing(target_poly, gx_raw, gy_raw, rokkanal_typ,
1071:            _gx_pre, _gy_pre = _parse_genomforing(
1198:            _gx_gen, _gy_gen = _parse_genomforing(
1734:    gx_val, gy_val = _parse_genomforing(
```

- rad 1071: `_eldstad_body`. `placement_x`/`placement_y` ar lokala meter, redan klampade av `_klampa_placement_till_inre` (rad 1054-1061). Skickas som `placement_x=placement_x, placement_y=placement_y`.
- rad 1198: samma `_eldstad_body`, i fasad-grenen. `placement_x`/`placement_y` i scopen ar fortfarande de klampade vardena (not None kravs pa rad 1182). Skickas som `placement_x=placement_x, placement_y=placement_y`.
- rad 1734: `api_fasad_forhandsvisning`. `px`/`py` ar floats parsade fran `placement_x`/`placement_y` + klampning (rad 1717-1723). Skickas som `placement_x=px, placement_y=py`.

Alla tre anropare har placement; inget lamnas utan kontroll.

Nyckelord: amatt.

## BGD - tester
Status: OK

Ny fil: `tests/test_amatt_grans_687.py` (8 tester). Riktad korning av nya filen + alla befintliga testfiler som innehaller 'genomforing_x':

```
tests/test_a_matt_562.py
tests/test_fasad_a_matt_590.py
tests/test_genomforing_steg_577.py
tests/test_rattning_411.py
tests/test_skorsten_hojd_559.py
tests/test_planritning_565.py
```

Pytest-slutrad (riktad):
```
82 passed, 13 skipped, 6 warnings in 40.49s
```

Playwright-slutrad (riktad): EJ KORD (inga Playwright-tester ingick i den riktade mangden; ingar i sviten).

Nyckelord: tester.

## BGE - svit och commit
Status: OK

Svit kord EXAKT EN GANG via `nohup bash scripts/svit.sh 687 ... & disown`:

```
FAS A RESULTAT: passed=4508 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4584 failed=0 errors=0 skipped=10
```

Pytest-slutrad per fas:
```
4508 passed, 10 skipped, 51 warnings in 1558.15s (0:25:58)
74 passed, 22 warnings in 123.27s (0:02:03)
2 passed in 9.57s
```

Playwright-slutrad: ingen separat Playwright-fas (Playwright-tester kors som del av pytest i fas A).

Grona -> commit och push:
```
commit f75f165fbed2208eb0e0b7ff8bf022be0d9258eb
Author: Max Wallin <max@Maxs-MBP.lan>
Date:   Sun Nov 29 08:17:46 2026 +0100

    Ko 687: A-matt hogst 6,0 m valideras pa servern

 startklart/routes/eldstad.py  | 19 ++++++++---
 tests/test_amatt_grans_687.py | 79 +++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 94 insertions(+), 4 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   aab4184..f75f165  main -> main
```

Diffen for `startklart/routes/eldstad.py`:
```
@@ -392,7 +392,8 @@
 _A_MATT_MAX_M = 6.0

-def _parse_genomforing(target_poly, gx_raw, gy_raw, rokkanal_typ):
+def _parse_genomforing(target_poly, gx_raw, gy_raw, rokkanal_typ,
+                       placement_x=None, placement_y=None):
@@ -417,6 +418,13 @@
     if not target_poly.buffer(1e-9).contains(_Pt(_wx, _wy)):
         raise HTTPException(
             400, 'Genomf\u00f6ringen m\u00e5ste ligga inom byggnaden')
+    if placement_x is not None and placement_y is not None:
+        _dx = gx - float(placement_x)
+        _dy = gy - float(placement_y)
+        _L = (_dx * _dx + _dy * _dy) ** 0.5
+        if _L > _A_MATT_MAX_M + 0.005:
+            raise HTTPException(
+                400, 'A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m')
     return gx, gy
```

Tre anropare uppdaterade med `placement_x=..., placement_y=...`.

Nyckelord: SAMLAT.

## Forslag
- Klienten (`static/js/eldstad.js` ELD_AMATT_MAX_M och radnummer 1897-1909) tar UX-ansvaret fortfarande; serverkontrollen ar nu belt och hangslen mot manipulerade klienter. Overvag en liten regression-test som skickar en formad request utan klient-klampning direkt mot `/api/generate/eldstad` (ej med i spec; kan vanta).
- Felmeddelandet ar generiskt. Om fler platsregler for genomforing tillkommer kan en gemensam prefix ('A-m\u00e5ttet: ...') underlatta logg-filtrering.

## Slutstatus
- HEAD main: `f75f165fbed2208eb0e0b7ff8bf022be0d9258eb`
- origin/main: `f75f165fbed2208eb0e0b7ff8bf022be0d9258eb`
- git status: ren
- VPS: ej kontrollerad.

SAMLAT
