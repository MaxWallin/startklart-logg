# Session 689 - rapport

## BGI - kod (OK)

Sparade de inkomna placement_x/placement_y som `_px_in_oklampad`/`_py_in_oklampad`
fore `_klampa_placement_till_inre` och skickade dem till `_parse_genomforing`
i bada `_eldstad_body`-anropen (ca 1062 och 1198) samt i
`api_fasad_forhandsvisning` (ca 1731). Nyckelord: oklampad.

Diff:

```
diff --git a/startklart/routes/eldstad.py b/startklart/routes/eldstad.py
@@ -1059,6 +1059,8 @@ def _eldstad_body(
                       target_poly.bounds[1] + placement_y)
             if not target_poly.buffer(0.5).contains(dot):
                 raise HTTPException(400, 'Placeringen ligger utanfor byggnaden')
+            _px_in_oklampad = placement_x
+            _py_in_oklampad = placement_y
             _nx, _ny, _klampad = _klampa_placement_till_inre(
@@ -1070,7 +1072,7 @@ def _eldstad_body(
             _placement_m = (placement_x, placement_y)
             _gx_pre, _gy_pre = _parse_genomforing(
                 target_poly, genomforing_x, genomforing_y, rokkanal_typ,
-                placement_x=placement_x, placement_y=placement_y)
+                placement_x=_px_in_oklampad, placement_y=_py_in_oklampad)
@@ -1197,7 +1199,7 @@ def _eldstad_body(
             _gx_gen, _gy_gen = _parse_genomforing(
                 target_poly, genomforing_x, genomforing_y, rokkanal_typ,
-                placement_x=placement_x, placement_y=placement_y)
+                placement_x=_px_in_oklampad, placement_y=_py_in_oklampad)
@@ -1728,12 +1730,14 @@ def api_fasad_forhandsvisning(
         py = float(str(placement_y).replace(',', '.'))
     except (ValueError, TypeError):
         raise HTTPException(400, 'placement_x/y: maste vara tal')
+    _px_in_oklampad = px
+    _py_in_oklampad = py
     _nx, _ny, _ = _klampa_placement_till_inre(
         target_poly, px, py, eld_riktning_grad=eld_riktning_grad)
     px, py = _nx, _ny
     gx_val, gy_val = _parse_genomforing(
         target_poly, genomforing_x, genomforing_y, rokkanal_typ,
-        placement_x=px, placement_y=py)
+        placement_x=_px_in_oklampad, placement_y=_py_in_oklampad)
```

Status: OK

## BGJ - tester (OK)

Lade fyra nya tester i tests/test_amatt_grans_687.py (befintliga orord):

- `test_689_klampning_pavisas` - klampning (0.05, 10.0) -> (0.55, 10.0), klampad=True.
- `test_689_endpoint_L6_fran_oklampad_passerar_a_matt` - endpoint med L=6.0 fran
  oklampad (6.021 fran klampad); svar ar inte A-matt 400.
- `test_689_endpoint_L6_5_fran_oklampad_ger_400` - endpoint L=6.5 ger 400 med
  exakt texten.
- `test_689_anroparen_skickar_oklampade_varden(monkeypatch)` - monkeypatchar
  `_parse_genomforing` och verifierar att anroparen skickar de inkomna
  oklampade (_PX_IN_689, _PY_IN_689) vardena.

Riktad korning (test_amatt_grans_687.py + 687:s sex filer):

```
collected 99 items
tests/test_amatt_grans_687.py ............                               [ 12%]
tests/test_a_matt_562.py ........................                        [ 36%]
tests/test_fasad_a_matt_590.py ....                                      [ 40%]
tests/test_genomforing_steg_577.py sssssssssssss                         [ 53%]
tests/test_rattning_411.py ......................                        [ 75%]
tests/test_skorsten_hojd_559.py ...........                              [ 86%]
tests/test_planritning_565.py .............                              [100%]
================= 86 passed, 13 skipped, 6 warnings in 46.29s ==================
```

Nyckelord: tester. Status: OK

## BGK - svit och commit (STOPP)

Sviten korde EN GANG via `bash scripts/svit.sh 689`.

Pytest fas A slutrad:

```
21 failed, 4113 passed, 378 skipped, 51 warnings, 10 errors in 2535.92s (0:42:15)
```

Svit-slutrad:

```
FAS B RESULTAT: passed=50 failed=0 errors=0 skipped=26
SVIT RESULTAT: passed=4163 failed=21 errors=10 skipped=404
SVIT STOPP: skipped=404 failed=21 errors=10
```

Felen ar infrastruktur, inte fran mina andringar:

- 10 ERRORs: `OKORDA MIGRATIONER - kor scripts/migrate.py:
  006_doktyp_produktblad.sql` (se CLAUDE.md: migrationen vantar okord).
- 21 FAILEDs (bl.a. `test_rivning_ui_439.py:57 RuntimeError: live_server
  /health svarade inte inom 30 s`) i rivning/pilotkod-tester som beror pa
  live_server-setup och migrationen ovan.

Inget fel innehaller 'amatt', '689' eller ror eldstadsflodet; de 687+689-nara
testerna (`test_amatt_grans_687.py` m.fl.) ingar i de 4113 passed.

Enligt specmall 689-BGK ("Inte grona: ingen commit, arbete till
output/parkerat_689/, STOPP") har jag:

- INTE committat.
- Kopierat bada andrade filerna + diff till `output/parkerat_689/`:
  `eldstad.py`, `test_amatt_grans_687.py`, `689_diff.patch`.
- Rullat tillbaka arbetstradet (`git checkout -- ...`).

Nyckelord: SAMLAT. Status: STOPP (orsak: sviten inte gron pga
infrastrukturfel, inga av mina andringar incheckade).

## Forslag

- Kor migrationen `006_doktyp_produktblad.sql` pa sin dedikerade session (den
  ar redan planerad enligt CLAUDE.md), och kor om 689-koden utan andringar
  dar sviten da bor vara gron.
- Tills vidare ligger 689-arbetet i `output/parkerat_689/` och kan
  appliceras med `git apply output/parkerat_689/689_diff.patch`.

## Slutstatus

```
HEAD main (lokalt): f75f165fbed2208eb0e0b7ff8bf022be0d9258eb
origin/main:        f75f165fbed2208eb0e0b7ff8bf022be0d9258eb
git status:         nothing to commit, working tree clean
VPS:                ej kontrollerad
```

SAMLAT
