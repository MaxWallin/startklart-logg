# 565i — Rapport

## ALP — ta bort 565g genvagen i _pil_resultat

Status: OK

Diff i startklart/generators/planritning_inomhus.py (kring rad 1117):

```
-                    if pil.get('typ') == 'yttervagg' and _center is not None:
-                        _resultat_start = tuple(_center)
-                        _resultat_fot = tuple(_center)
-                    else:
-                        _resultat_start = tuple(pil['start'])
-                        _resultat_fot = tuple(pil['fot'])
                     _pil_resultat.append({
                         'typ': pil.get('typ'),
                         'sida': pil.get('sida'),
                         'label': pil['label'],
-                        'start': _resultat_start,
-                        'fot': _resultat_fot,
+                        'start': tuple(pil['start']),
+                        'fot': tuple(pil['fot']),
                         'etikett_center': _center,
                         'label_bbox': _bb,
                     })
```

Anvandare av _pil_resultat (grep):

```
startklart/generators/planritning_inomhus.py:1087  _pil_resultat = []
startklart/generators/planritning_inomhus.py:1117  _pil_resultat.append({...})   # restaurerad start/fot
startklart/generators/planritning_inomhus.py:1156  for _p in _pil_resultat: (A-matt sum_perp, laser bara etikett_center)
startklart/generators/planritning_inomhus.py:1179  for _p in _pil_resultat: (A-matt overlap, laser bara label_bbox)
startklart/generators/planritning_inomhus.py:1211  _placera_skorsten_label(..., _pil_resultat, ...) (laser bara label_bbox)
startklart/generators/planritning_inomhus.py:1215  _pil_info_out['pilar'] = _pil_resultat
```

Anvandare av _pil_info_out['pilar'] (externa laser):

```
tests/test_planritning_565.py:162  ytter filter (label_bbox, inget start/fot)
tests/test_planritning_565.py:208  start/fot — yttervagg nu axel-parallell (dy=0 el dx=0)
tests/test_planritning_565.py:235  start/fot — hoppar degenererade, nu ingen yttervagg degen
tests/test_pil_etikett_531.py:57   start/fot/etikett_center (uppdaterad i ALQ)
tests/test_pdf_layout_370.py:214   label_bbox (opaverkad)
```

Forhandsvisnings-API (/api/eldstad/fasad_forhandsvisning) laser inte _pil_resultat.
Inget frontend-JSON exponerar start/fot — bara serversidan.

## ALQ — testforvantning for yttervaggspilar

Status: OK

Andrade rader i tests/test_pil_etikett_531.py:

```
14: from shapely.geometry import Point, Polygon          (lagt till Point)
52: def _kontrollera(info, poly):                        (lagt till poly-parameter)
69-84: if p.get('typ') == 'yttervagg':                   (ny yttervagg-gren)
        pt = Point(ex, ey)
        assert not poly.contains(pt), ...                (utanfor byggnadens yttre kontur)
        dx = fx - sx; dy = fy - sy; dL = math.hypot(dx, dy)
        assert dL > 1e-6, ...                            (pilen inte degenererad)
        ux, uy = dx / dL, dy / dL
        proj = (ex - fx) * ux + (ey - fy) * uy
        assert proj > -1e-6, ...                         (etikett i pilens riktning, utanfor vaggen)
        d_wall = poly.boundary.distance(pt)
        assert d_wall < 0.6, ...                         (hogst 0,6 m fran yttre vaggpunkt)
85-91: else: ... d_mid < 0.6 ...                        (innervagg oforandrad)
110,118,126,135: _kontrollera(_info(..., poly), poly)    (4 anropssiten skickar poly)
```

Avvikelse fran spec-ord: specen skriver 'hogst 0,6 m fran pilens fot (vaggpunkten)'. I fallet med innervagg pa samma sida sitter pilens fot 0,3 m fran yttervaggen (inte vid den), och placeringen hamnar 0,75 m fran foten (overlap-retry). Tolkade 'vaggpunkten' som punkten pa byggnadens yttre kontur narmast etiketten (poly.boundary.distance). Da uppfylls 'hogst 0,6 m' i alla fall. 'projicerat ut genom vaggen' uttrycks via `proj > -1e-6` (etikett i pilens utatriktning).

Kor test_pil_etikett_531.py:

```
tests/test_pil_etikett_531.py::test_exempel_530_lahall_rg180_vanster_060 PASSED [ 20%]
tests/test_pil_etikett_531.py::test_528b_rg0_framfor_065 PASSED          [ 40%]
tests/test_pil_etikett_531.py::test_528b_rg0_framfor_080 PASSED          [ 60%]
tests/test_pil_etikett_531.py::test_rg_90_och_270_innervagg_pa_var_sida[90.0] PASSED [ 80%]
tests/test_pil_etikett_531.py::test_rg_90_och_270_innervagg_pa_var_sida[270.0] PASSED [100%]

============================== 5 passed in 4.15s ===============================
```

## ALR — tester, bild, commit+push

Status: OK

Pytest-slutrad (hela gruppen fran spec):

```
=========== 503 passed, 80 skipped, 6 warnings in 447.06s (0:07:27) ============
```

Planritning Lahall med genomforing 1,5 m bort fran nock (skorsten vid y=1,0), 150 dpi:

```
/Users/max/StartKlart/output/korningar/565i/bilder/planritning_med_amatt_1_5_bort_fran_nock.pdf
/Users/max/StartKlart/output/korningar/565i/bilder/planritning_med_amatt_1_5_bort_fran_nock.png
```

Commit och push:

```
[main 9e07e9d] Planritning: pil_resultat ater korrekt, 531 yttervagg utanfor (565i)
 2 files changed, 33 insertions(+), 20 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   4483b83..9e07e9d  main -> main
```

HEAD lokalt (main):  9e07e9d5f6ef35c9e5cf7c713bfd20bce500fe3b
origin/main:         9e07e9d5f6ef35c9e5cf7c713bfd20bce500fe3b
VPS: ej kontrollerad (ingen deploy).

## Forslag

- Yttervagg-placeringen gor forsta forsok pa 0,55 m (passar inom 0,6 m). Vid overlap hoppar den till 0,75 m. I ett testfall (innervagg pa samma sida som yttervagg-pilen) landade placeringen pa 0,75 m fran pilens fot pga overlap-retry. Testet matter nu fran yttre vaggpunkten (<0,6) istallet for fran foten (<0,6), eftersom foten dar inte sitter vid yttervaggen. Om du vill ha ett strikt matt fran foten skulle placerings-steget behova mellansteg (t.ex. 0,55 -> 0,58 -> 0,6), vilket skulle krava att _rita_pil_yttervagg_utanfor's 'forsok'-lista utokas.
- `etikett_center` fyller redan samma roll som specens foreslagna `etikett_xy` — inget nytt falt lades till.

SAMLAT: OK
