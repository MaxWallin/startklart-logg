# 566c - Test 501q: zon = nyckelplanens ruta

## ANZ - andring i testet (_plan_nyckel_zon_pt)

Status: OK

_plan_nyckel_zon_pt skrevs om. Istallet for en zon ur rubrikens
textbredd (`bb[0] - 350`, `bb[2] + 30`) tar zonen nu bbox for alla
ritobjekt i nyckelplanens/planskissens omrade: textrubriken ankrar
sokningen, segmenten lases ur sidans content-stream (pymupdfs
`page.get_drawings()` missar polygon-pathen for axelriktade
rektanglar) och zonen vaxer genom flood-fill (6 mm utvidgning) tills
den omfattar polygon, A/B- och norrpilar samt etiketter, med 2 mm
marginal. Papperets ram och ramlika kantlinjer filtreras bort.

Diff:

```diff
diff --git a/tests/test_fasadritning_tva_blad_501.py b/tests/test_fasadritning_tva_blad_501.py
--- a/tests/test_fasadritning_tva_blad_501.py
+++ b/tests/test_fasadritning_tva_blad_501.py
@@ -656,8 +656,78 @@ def _horisontella_dashed(page):
 
 
 def _plan_nyckel_zon_pt(page):
-    '''Zon runt planskiss/nyckelplan som inte ska rakna som fasaddim.'''
-    zoner = []
+    '''Zon runt planskiss/nyckelplan: bbox for alla ritobjekt i omradet.
+
+    Textrubriken 'Nyckelplan' eller 'Planskiss 1:' ankrar sokningen.
+    Segmenten lases direkt ur sidans content-stream (pymupdfs
+    get_drawings missar polygon-pathen). Zonen vaxer genom flood-fill:
+    varje segment inom en liten utvidgning slukas, och nar zonen
+    stannar ger den nyckelplanens hela ritade yta - polygon,
+    A/B- och norrpilar, etiketter - utan att na fasadens matt.
+    '''
+    pt_per_mm = 72.0 / 25.4
+    marginal_pt = 2.0 * pt_per_mm
+    expand_pt = 6.0 * pt_per_mm
+    kant_pt = 40.0
+    pap_h = page.rect.height
+    pap_w = page.rect.width
+    doc = page.parent
+
+    def _add(x0, y0, x1, y1):
+        xmin, xmax = min(x0, x1), max(x0, x1)
+        ymin, ymax = min(y0, y1), max(y0, y1)
+        w = xmax - xmin
+        h = ymax - ymin
+        if w > pap_w * 0.8 and h > pap_h * 0.8:
+            return
+        if w > pap_w * 0.5 and ymax < kant_pt:
+            return
+        if w > pap_w * 0.5 and ymin > pap_h - kant_pt:
+            return
+        if h > pap_h * 0.5 and xmax < kant_pt:
+            return
+        if h > pap_h * 0.5 and xmin > pap_w - kant_pt:
+            return
+        segs.append((xmin, ymin, xmax, ymax))
+
+    segs = []
+    for xref in page.get_contents():
+        try:
+            stream = doc.xref_stream(xref).decode('latin-1',
+                                                   errors='ignore')
+        except Exception:
+            continue
+        cx = cy = sx = sy = None
+        for raw in stream.split('\n'):
+            parts = raw.split()
+            if not parts:
+                continue
+            op = parts[-1]
+            if op == 'm' and len(parts) == 3:
+                try:
+                    cx, cy = float(parts[0]), float(parts[1])
+                    sx, sy = cx, cy
+                except ValueError:
+                    cx = cy = None
+            elif op == 'l' and len(parts) == 3 and cx is not None:
+                try:
+                    nx, ny = float(parts[0]), float(parts[1])
+                    _add(cx, pap_h - cy, nx, pap_h - ny)
+                    cx, cy = nx, ny
+                except ValueError:
+                    pass
+            elif op == 'h' and cx is not None and sx is not None:
+                _add(cx, pap_h - cy, sx, pap_h - sy)
+                cx, cy = sx, sy
+            elif op == 're' and len(parts) == 5:
+                try:
+                    x, y = float(parts[0]), float(parts[1])
+                    w, h = float(parts[2]), float(parts[3])
+                    _add(x, pap_h - (y + h), x + w, pap_h - y)
+                    cx = cy = sx = sy = None
+                except ValueError:
+                    pass
+    ankare = []
     for block in page.get_text('dict').get('blocks', []):
         for line in block.get('lines', []):
             for span in line.get('spans', []):
@@ -666,8 +736,32 @@ def _plan_nyckel_zon_pt(page):
                 if not bb:
                     continue
                 if txt.startswith('Planskiss 1:') or 'Nyckelplan' in txt:
-                    zoner.append((bb[0] - 350, bb[1] - 200,
-                                  bb[2] + 30, bb[3] + 200))
+                    ankare.append(bb)
+    if not ankare:
+        return []
+    zoner = []
+    for bb in ankare:
+        zon = [bb[0], bb[1], bb[2], bb[3]]
+        remaining = list(segs)
+        progress = True
+        while progress:
+            progress = False
+            kvar = []
+            for s in remaining:
+                if (s[0] <= zon[2] + expand_pt
+                        and s[2] >= zon[0] - expand_pt
+                        and s[1] <= zon[3] + expand_pt
+                        and s[3] >= zon[1] - expand_pt):
+                    zon[0] = min(zon[0], s[0])
+                    zon[1] = min(zon[1], s[1])
+                    zon[2] = max(zon[2], s[2])
+                    zon[3] = max(zon[3], s[3])
+                    progress = True
+                else:
+                    kvar.append(s)
+            remaining = kvar
+        zoner.append((zon[0] - marginal_pt, zon[1] - marginal_pt,
+                      zon[2] + marginal_pt, zon[3] + marginal_pt))
     return zoner
```

Ingen andring i startklart/. Endast _plan_nyckel_zon_pt-funktionens
rader i tests/test_fasadritning_tva_blad_501.py beroras.

## AOA - kontroll av att testet fortfarande fangar fel

Status: OK (oforandrat fasadmatt-antal nar man lagger till pilen 'S')

Lodratta mattlinjer som `_lodratta_dim(page)` plockar upp, filtrerade
med gammal respektive ny zon. Rakningen gjord via
`output/korningar/566c/aoa_diag.py`.

```
lahall_sadeltak blad 1: fore=2 efter=4
  fore_x_pt  = [53.9, 110.6]
  efter_x_pt = [53.9, 110.6, 909.9, 966.6]
  forsvunna_x_pt = []
lahall_sadeltak blad 2: fore=2 efter=5
  fore_x_pt  = [53.9, 110.6]
  efter_x_pt = [53.9, 110.6, 700.2, 756.9, 813.5]
  forsvunna_x_pt = []
valmat_15x10 blad 1: fore=5 efter=5
  fore_x_pt  = [104.9, 133.2, 614.3, 642.6, 1079.3]
  efter_x_pt = [104.9, 133.2, 614.3, 642.6, 671.0]
  forsvunna_x_pt = [1079.3]
valmat_15x10 blad 2: fore=2 efter=5
  fore_x_pt  = [53.9, 110.6]
  efter_x_pt = [53.9, 110.6, 773.9, 830.6, 887.2]
  forsvunna_x_pt = []
```

Tolkning:
- Pilen 'S' (x=1079.3 pt) fangades fore pa valmat_15x10 blad 1 och
  forsvinner nu - zonen tacker den och den rangas inte langre som
  fasadmatt. `forsvunna_x_pt=[1079.3]` ar precis bara pilen 'S',
  inga ovriga fasadmatt droppas av nya zonen.
- Pa ovriga blad hade gamla zonen `(bb[0]-350, bb[2]+30)` svept over
  hela hogerhalvan och trangt in i fasadens dim-linjer; nya zonen
  haller sig till nyckelplanens ritade yta, sa fler fasadmatt
  kvarstar for kontroll (fore=2 -> efter=4/5). De extra matten
  passerar hjalplinjekontrollen - testet gar igenom.
- Ingen fasadmattpunkt har fallit bort pa grund av andringen.

## AOB - tester och avslut

Status: OK

Korda tester:

```
tests/test_fasadritning_tva_blad_501.py ...............................  [ 30%]
tests/test_fasadritning_aa.py ..................                         [ 48%]
tests/test_nock_vaderstreck_566.py .....                                 [ 53%]
tests/test_pdf_layout_370.py ....................................sss..s  [ 95%]
tests/test_planritning_namnruta_537.py .....                             [100%]

============= 97 passed, 4 skipped, 5 warnings in 85.49s (0:01:25) =============
```

HELA SVITEN KORS INTE.

Commit och push pa main - se HEAD-raderna nedan.

SAMLAT: OK

## Forslag

- Content-stream-parsningen inuti `_plan_nyckel_zon_pt` ar en
  arbetsomgang runt att `page.get_drawings()` i pymupdf 1.24+ hoppar
  over matplotlibs axelriktade polygon-path-er. Bade `_lodratta_dim`
  och `_horisontella_dashed` lutar sig mot `get_drawings()` for sin
  bredd-/dash-filtrering, sa for narvarande fungerar de fortfarande.
  Om denna buggy kvarstar i en nyare pymupdf, kan en delad
  hjalpare som alltid parsar content-stream vara vard att overvaga -
  men inte ratt tid for det nu.
- `aoa_diag.py` ligger kvar i `output/korningar/566c/` for aterbruk
  om jamforelsen behovs igen.

## HEAD

HEAD lokalt (main): 832b109656ef3cbc5a3abdee05c1feb3c64a8265
origin/main EFTER push: 832b109656ef3cbc5a3abdee05c1feb3c64a8265
VPS: ej kontrollerad

SAMLAT: OK
