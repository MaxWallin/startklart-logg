# Session 590 — Fasad: A-mattet projicerat i varje fasads plan

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja. Ingen deploy.

## AQO — Kartlagg (projicerat)

Spec-storlek:
```
    2735 /Users/max/StartKlart/output/spec/590_fasad_a_matt_projicerat.md
```

A-m forekomster i generators (fore andring):
```
startklart/generators/fasadritning.py:1271: 'A-m\u00e5tt ' + _fmt(a_matt_m) + ' m',
startklart/generators/fasadritning.py:1775: sk.append('A-m\u00e5tt ' + _fmt(_am)
startklart/generators/fasadritning.py:1832: sk_rader.append('A-m\u00e5tt ' + _fmt(_am)
startklart/generators/planritning_inomhus.py:1163: _a_label = 'A-m\u00e5tt %s m' % (
```

Var A-mattet ritas:
- Langsida: `_rita_vy_langsida` (rad 1469 ff) kallar `_rita_invandig_rokkanal` med `_ex_vy = skorsten_x_m`, `sx_vy = _px` (bada speglas vid flip). Linjen gar fran ex_vy till sx_vy.
- Gavel: `_rita_vy_gavel` (rad 1632 ff) kallar `_rita_invandig_rokkanal` med `_ey_vy = skorsten_y_m`, `sy_vy = _py`.
- `_rita_invandig_rokkanal` (rad 1205 ff) ritade A-mattlinjen med langden `|ex_vy - gx_vy|` men etiketten `_fmt(a_matt_m)` (plan-avstandet). Linje och etikett divergerade.
- Anmarkningar: `_bygg_anmarkningar_grupper` (rad 1744) och `_bygg_anmarkningar_rader` (rad 1802) satte 'A-matt X m (horisontellt avstand eldstad-skorsten).'

A-matt i meta: `d['_a_matt_m']` kommer fran `a_matt_user` (rad 1864) om anvandaren angivit, annars fran `rules.skorsten_genomforing.genomforing` som returnerar `a_punkt_m = sqrt((px-ex)^2 + (py-ey)^2)`. Dvs plan-avstand. 2,12 kommer fran anvandarens inmatning.

LAHALL 12:9-fallet (rak byggnad, lang_b -> oster, gav_a -> soder):
- Eldstad local (6.84, 10.00), genomforing local (7.24, 7.88).
- Plan-avstand: sqrt(0.4^2 + 2.12^2) = 2.157 m (anvandaren angav 2.12).
- Projicerat pa langsida (oster): |6.84 - 7.24| = 0,40 m.
- Projicerat pa gavel (soder): |10.00 - 7.88| = 2,12 m.
- Sida sett utifran: lang_b flip=rh=False -> drawing_x = local x utan spegling; eldstad till vanster om skorsten i vyn. gav_a flip=rh=False -> drawing_x = local y utan spegling; eldstad till hoger om skorsten i vyn.

Status: OK

## AQP — Ratta (A-matt)

Andringar i `startklart/generators/fasadritning.py`:
```
@@ -1255,7 +1255,8 @@ _rita_invandig_rokkanal
-    if med_a_matt and abs(ex_vy_m - gx_vy_m) > 1e-6:
+    projicerat_m = round(abs(ex_vy_m - gx_vy_m), 2)
+    if med_a_matt and projicerat_m >= 0.05:
...
-                'A-m\u00e5tt ' + _fmt(a_matt_m) + ' m',
+                'A-m\u00e5tt ' + _fmt(projicerat_m) + ' m',
@@ _rita_vy_langsida (lang 1618)
+        _proj_lang = round(abs(_ex_vy - sx_vy), 2)
-                                             and abs(_ex_vy - sx_vy) > 1e-6),
+                                             and _proj_lang >= 0.05),
@@ _rita_vy_gavel (lang 1725)
+        _proj_gav = round(abs(_ey_vy - sy_vy), 2)
-                                             and abs(_ey_vy - sy_vy) > 1e-6),
+                                             and _proj_gav >= 0.05),
@@ _bygg_anmarkningar_grupper (lang 1777) + _bygg_anmarkningar_rader (lang 1834)
-                        'eldstad\u2013skorsten).')
+                        'eldstad\u2013skorsten i plan).')
```

LAHALL-fallet efter fix (meta):
```
meta.a_matt_m=2.12 meta.langsida=\u00f6ster meta.gavel=s\u00f6der
```

Status: OK

## AQQ — Tester och bilder (F01.png)

Ny testfil: `tests/test_fasad_a_matt_590.py` (4 tester).

```
tests/test_fasad_a_matt_590.py ....                                      [100%]
======================== 4 passed, 5 warnings in 2.41s =========================
```

Relaterade tester (fasad/genomforing/skorsten) 272 pass + 31 skip:
```
272 passed, 31 skipped, 6 warnings in 184.61s (0:03:04)
```

Bredare grep-urval (109 filer; manga ovidkommande mejl/sparr) hade 19 forhandsexisterande fel i mejl/sparr/nedladdning (saknar MEJL_TRANSPORT i env), orelaterat min andring:
```
19 failed, 963 passed, 151 skipped, 6 warnings in 319.41s
```
Exempel: test_mejl_kund_541::test_c_server_avvisar_ogiltig_epost -> `{"detail":"Mejlutskick ar inte konfigurerat"}` (503).

Bilder (120 dpi) via `scripts/korningar/590_render.py`:
```
-rw-r--r-- 1 max staff 124321 Nov 22 10:06 /Users/max/StartKlart/output/korningar/590/F01.png
-rw-r--r-- 1 max staff 131071 Nov 22 10:06 /Users/max/StartKlart/output/korningar/590/F02.png
```

Status: OK

## AQR — Avslut (SAMLAT)

Commit:
```
[main 488b1fc] Fasad: A-matt projicerat per fasad (590)
 3 files changed, 178 insertions(+), 6 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   ec7fbd0..488b1fc  main -> main
```

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/590.md
```

HEAD lokalt: 488b1fc559f207147f09b2cf419fd1f9afb3928d
HEAD origin/main: 488b1fc559f207147f09b2cf419fd1f9afb3928d
git branch --show-current: main
VPS ej kontrollerad.

Status: OK

## Forslag

- Lagga till ett e2e-test som ritar LAHALL 12:9 med en vriden polygon (OBB-vinkel 30 grader) och verifierar cos/sin-projektionen pa langsida och gavel samtidigt. Nuvarande test_b anvander lokala koordinater direkt; det verifierar matematiken men inte polygon->OBB-vagen.
- Eldstad-sida (test_c) verifieras via `Eldstad`-textens x-position. Ett snavare test skulle plocka ut eldstadens rektangelkontur fran linjedata och jamfora med skorstenens rektangel, for att inte lita pa textpositionering.

SAMLAT: OK
