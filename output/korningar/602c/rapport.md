# Session 602c — Planritning roteras till huvudaxeln vid strikt skala (Lulea 1:100)

## ASQ — Kartlagg
Status: OK

git status och pull:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
---
Already up to date.
---
70daf3f Lulea planritning 1:100 (602b)
e09278a Sparrhook: tillatna testandringar, stada dod kod (603)
```

Fasadritningen laser byggnadens orientering via `startklart/generators/fasad_geometri.py:40 byggnad_matt(polygon)` som anvander `polygon.minimum_rotated_rectangle` och returnerar `(langd, bredd, vinkel)`. Vinkeln ar langsta sidans vinkel mot +x i grader, normaliserad till `[0, 180)`.

Fasadritningen plockar OBB-centrum via `poly_s.minimum_rotated_rectangle.centroid` och anvander `lang_normal`/`gavel_normal` for A-pilar och fasadriktning.

`startklart/generators/planritning_inomhus.py` oversatter koordinater till display-space enbart via translation:
```
display_coords = [(x - minx, y - miny) for x, y in building_poly.exterior.coords]
```
(se rad 1324 och 1400 i 70daf3f).

Mattpilar och etiketter skapas horisontellt av `_rita_pil_vagg`/`_rita_pil_yttervagg_utanfor` (ingen `rotation=` pa `ax.text`).

Norrpilen tecknas av `_fasad_norrpil(fig, ..., x_mm, y_mm)` i `startklart/generators/fasadritning.py:1034`, rakt upp i figurkoordinater.

## ASR — Ratta
Status: OK

Tillagda helpers i `startklart/generators/planritning_inomhus.py`:
```
def _obb_rotation_deg(polygon):
    from .fasad_geometri import byggnad_matt
    _, _, vinkel = byggnad_matt(polygon)
    if vinkel > 90.0:
        return 180.0 - vinkel
    return -vinkel


def _rotera_punkt(p, cx, cy, deg):
    r = math.radians(deg)
    x, y = p[0] - cx, p[1] - cy
    nx = x * math.cos(r) - y * math.sin(r)
    ny = x * math.sin(r) + y * math.cos(r)
    return (nx + cx, ny + cy)


def _rita_norrpil_roterad(fig, pap_w_mm, pap_h_mm, x_mm, y_mm, vinkel_deg=0.0):
    ...
```

I `generate_planritning_inomhus_pdf`: efter forsta papperskontrollen, om `not auto_skala and skala is not None and paper not in ('A3', 'A4')` ber vi `_obb_rotation_deg(building_poly)`. Overstiger rotationen 0.5° roteras `building_poly`, `object_pos_m`, `skorsten_pos_m` och `vaggsvar['riktning_grad']` kring byggnadens lokala centroid. Ryms den roterade pa A3 (eller A2 vid tillat_a2) tas den i bruk; annars faller koden tillbaka till ursprungstillstand och returnerar som 602b.

Norrpilen tecknas med `_rita_norrpil_roterad(fig, ..., vinkel_deg=rotation_deg)` sa att den fortfarande pekar mot verklig norr.

`_pil_info_out['rotation_deg']` och `_pil_info_out['norrpil_vinkel_deg']` exponeras for granskning.

## ASS — Tester och bilder
Status: OK

Ny fil `tests/test_planritning_rotera_602c.py` (nyckelord: `passed`).

Kor relaterade tester:
```
tests/test_plan_skala_602b.py ...                                        [  4%]
tests/test_planritning_574.py ....                                       [ 11%]
tests/test_planritning_rubrik_574b.py ...                                [ 16%]
tests/test_skala_pdf.py .............                                    [ 37%]
tests/test_kommunprofil_2580_596.py .................                    [ 65%]
tests/test_kommunspecifika_handlingar_602.py ................            [ 91%]
tests/test_planritning_rotera_602c.py .....                              [100%]
======================= 61 passed, 6 warnings in 10.82s ========================
```

Server startad (MEJL_TRANSPORT=mock verifierat via `ps -E -p 16428`):
```
NEON VAKEN 1.5
SERVER OK
```

Rendering av ERSNAS 18:22 (riktig Lantmateri) via `POST /api/generate/eldstad`:
```
HTTP:200
zip: eldstad_lulea_ersnas_18_22_f91764ba/lulea_ersnas_18_22_eldstad.zip
warnings: ['Valfritt: Prestandadeklaration skorsten saknas']
```

Planritningen extraherad som PDF + 150 dpi PNG till `output/korningar/602c/planritning.{pdf,png}`. Textextraktion ur PDF:
```
Planritning – Eldstad (skala 1:100)
Luleå Ersnäs 18:22
...
Skala
1:100 (A3)
...
Kommun
Luleå kommun
```

Oppnad med Read (`output/korningar/602c/planritning.png`):
- Skala: 1:100 — OK
- Format: A3 (bred liggande) — OK
- Namnruta: "Luleå kommun", fastighet "Ersnäs 18:22", skala "1:100 (A3)" — OK
- Norrpil (ovre hornet): uppat-vanster (snedstalld), dvs. roterad for att fortfarande peka mot verklig norr — OK
- Eldstadens lage: oransje flammeruta med gron pil som pekar in mot byggnaden — OK
- Matt: "10,3 m" och "0,0 m" horisontella och lasbara — OK

Server stoppad:
```
stoppad
```

## AST — Avslut
Status: OK

Commit och push:
```
[main fadc208] Planritning: rotera vid strikt skala (602c)
 2 files changed, 259 insertions(+), 1 deletion(-)
 create mode 100644 tests/test_planritning_rotera_602c.py
---
To https://github.com/MaxWallin/StartKlart.git
   70daf3f..fadc208  main -> main
```

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/602c.md
```

## Forslag

- Nast gang ett nytt kommando pastas in: anvand `python3` istallet for `python` for att undvika `exit=127` i k.log (ses i granskningen for denna session). Ingen aterverkan pa resultatet.
- Overvaga att ocksa exponera rotationen i kundguiden/mejlet som informativ rad ("Planritningen roterad N° for att rymmas pa A3 1:100") sa fastighetsagaren vet att norrpilen avviker fran ritningens topp. Inget krav i piloten.

## HEAD
- HEAD lokalt (main): fadc2086d000fe2eb997574c991a5a9a3cef0263
- origin/main (efter push): fadc2086d000fe2eb997574c991a5a9a3cef0263
- VPS: ej kontrollerad (ingen deploy)

SAMLAT: OK
