# Rapport 565b — Planritning: mattexter utanfor, A-matt fritt

## AKN — mattexter utanfor

Status: OK

Yttervagg-pilarnas mattexter placeras utanfor byggnadens yttre polygon
i mattkedja med tunn gron hjalplinje fran fot till text. Implementerat
via ny funktion `_rita_pil_yttervagg_utanfor` i `planritning_inomhus.py`
som dispatchas fran pil-loopen nar `pil.get('typ') == 'yttervagg'`.
Innervagg-etiketter kvar via `_rita_pil_vagg`.

Uppdaterade rader i `tests/test_pdf_layout_370.py::test_pil_etikett_inom_inner`
(nyckelord `test_pil_etikett_inom_inner`):

```
--- a/tests/test_pdf_layout_370.py
+++ b/tests/test_pdf_layout_370.py
@@
 def test_pil_etikett_inom_inner(namn, poly, pos, rg, vgs):
-    fig, ax, dp, bw, bh, c, r, v = _rita(poly, pos[0], pos[1], rg, vgs)
+    # 565b (Max-beslut 2026-11-19): yttervagg-etiketter placeras UTANFOR
+    # byggnadens yttre polygon i mattkedja; innervagg-etiketter kvar
+    # innanfor inre polygonen med samma tolerans som tidigare.
+    poly_p = Polygon(poly)
+    minx, miny, maxx, maxy = poly_p.bounds
+    bw = maxx - minx
+    bh = maxy - miny
+    disp = [(x - minx, y - miny) for x, y in poly_p.exterior.coords]
+    dp = Polygon(disp)
+    _rg = rg if rg is not None else auto_riktning_grad(
+        dp, pos[0] - minx, pos[1] - miny)
+    vgs2 = dict(vgs or {})
+    vgs2['riktning_grad'] = _rg
+    fig = plt.figure(figsize=(10, 10))
+    ax = fig.add_axes([0.0, 0.04, 1.0, 0.88])
+    _info = {}
+    _draw_planritning_content(
+        ax, disp, dp, bw, bh, True,
+        (pos[0] - minx, pos[1] - miny), None, 'eldstad', 1,
+        'bottenvaning', 'T', '1', '2', beteckning='T 1:2',
+        rumsnamn='Vardagsrum', vaggsvar=vgs2, _pil_info_out=_info)
+    fig.canvas.draw()
     try:
         inner = inre_poly(dp)
-        bbs = _samla_bboxar(ax)
         hittade = 0
-        for text, bb_list in bbs.items():
-            if not (text.endswith(' m') and (',' in text or text == '< 1 m')):
+        for p in _info.get('pilar', []):
+            bb = p.get('label_bbox')
+            if bb is None:
                 continue
-            if 'Innerv' in text or 'inom' in text or 'Avst' in text:
-                continue
-            for bb in bb_list:
-                hittade += 1
-                assert _polygon_contains_bbox(inner, bb, tol=0.30), (
-                    namn, text, bb)
-        assert hittade >= 1, (namn, bbs)
+            hittade += 1
+            if p.get('typ') == 'yttervagg':
+                bb_poly = Polygon([(bb[0], bb[1]), (bb[2], bb[1]),
+                                    (bb[2], bb[3]), (bb[0], bb[3])])
+                try:
+                    _area = dp.intersection(bb_poly).area
+                except Exception:
+                    _area = 0.0
+                assert _area < 0.02, (namn, p.get('label'), bb, _area)
+            else:
+                assert _polygon_contains_bbox(inner, bb, tol=0.30), (
+                    namn, p.get('label'), bb)
+        assert hittade >= 1, (namn, _info)
     finally:
         plt.close(fig)
```

## AKO — A-matt fritt

Status: OK

A-mattets slutmarkering vid eldstaden flyttas ut utanfor eldstadssymbolen
(offset `_ELD_D/2 + 0.15` m langs A-matt-riktningen). Yttervagg-pilar som
gar parallellt (|dot| > 0.92) och inom 0,3 m fran A-matt-linjen skiftas
med `_ELD_W/2 - 0.05` m i perpendikular riktning. A-matt-etikettens sida
valjs efter summan av yttervagg-etiketternas perpendikul\u00e4ra position:
plats med farre pil-etiketter. Overlapp mot skorstenskvadraten
kontrolleras; flera avstands-faktorer forsoks (1.0, 1.5, 2.2, 3.0) tills
en placering utan overlap hittas.

```
startklart/generators/planritning_inomhus.py:
- _rita_pil_yttervagg_utanfor (ny funktion)
- _draw_planritning_content: A-matt drar enbart linje+rect+skorsten-text i
  forsta passet; parallella yttervagg-pilar skiftas; pil-loopen
  dispatchar yttervagg -> _rita_pil_yttervagg_utanfor; A-matt-tick vid
  eldstad och A-matt-etikett placeras efter pil-passet.
```

## AKP — tester

Status: OK

Nya testfall i `tests/test_planritning_565.py` (nyckelord `passed`):
`test_yttervagg_mattexter_utanfor_byggnad`,
`test_ingen_text_bbox_overlappar_skorstenskvadraten`,
`test_a_matt_text_overlappar_ingen_gron_pil`.

Samtliga specificerade tester kordes:

```
tests/test_planritning_565.py ........                                   [  8/8]
tests/test_pdf_layout_370.py ....................................sss..s  [45/45]
tests/test_a_matt_562.py ...........                                     [11/11]
tests/test_etiketter_overlapp_362.py ssss                                [ 0/ 4]
tests/test_planritning_namnruta_537.py .....                             [ 5/ 5]
tests/test_innervagg_etikett_361.py ........                             [ 8/ 8]
================== 70 passed, 8 skipped, 5 warnings in 22.42s ==================
```

HELA SVITEN KORS INTE (per instruktion).

## AKQ — bilder, avslut

Status: OK

Bilder renderade med `scripts/bilder_565b.py` till
`output/korningar/565b/bilder/` (150 dpi):

```
lahall_med_amatt_1_5_bort_fran_nock_F-01.png
lahall_med_amatt_1_5_bort_fran_nock_F-02.png
lahall_med_amatt_1_5_mot_nock_F-01.png
lahall_med_amatt_1_5_mot_nock_F-02.png
lahall_utan_amatt_F-01.png
lahall_utan_amatt_F-02.png
planritning_med_amatt_1_5_bort_fran_nock.pdf
planritning_med_amatt_1_5_bort_fran_nock.png
planritning_med_amatt_1_5_mot_nock.pdf
planritning_med_amatt_1_5_mot_nock.png
planritning_nara_innervagg.pdf
planritning_nara_innervagg.png
planritning_utan_amatt.pdf
planritning_utan_amatt.png
sammanfattning.json
```

Kommit och push gjord pa main utan deploy.

## Forslag

- A-matt-etikettens placering kan i vissa fall hamna inom
  grona pil-etikettens buffer utanfor byggnaden; nuvarande faktor-loop
  (1.0..3.0) losa det i dessa tre fall, men for extremt sma byggnader
  kan det behovas mer utrymmes-detektering.

## HEAD

- HEAD lokalt (main): `dd48fae6902d666b9b395aa89992a5d5f0e4c652`
- origin/main (EFTER push): `dd48fae6902d666b9b395aa89992a5d5f0e4c652`
- VPS ej kontrollerad (ingen deploy).

SAMLAT: OK
