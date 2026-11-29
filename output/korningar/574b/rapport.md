# Session 574b — Planritningens rubrik med vald skala

## AOR — andring

Status: OK

Fix i `startklart/generators/planritning_inomhus.py`:
- `_draw_planritning_content` tog emot ny parameter `skala` (default `None`).
- Rubriken bygger nu titeln med den skala som anvands:
  `Planritning – <plan_label> (skala 1:<s>)` dar `s = skala or _SCALE_PLAN`.
- `generate_planritning_inomhus_pdf` skickar `skala=s` (samma varde som
  namnrutan far, inkl. eventuell auto-eskalerad skala).

Diff:
```
 startklart/generators/planritning_inomhus.py | 7 ++++---
 1 file changed, 4 insertions(+), 3 deletions(-)
```

Nyckelord AOR i uppgift: `skala` — finns i andringen (parameternamn, format
`'skala 1:%d'`, lokal `_s_rubrik`).

## AOS — tester och avslut

Status: OK

Ny fil `tests/test_planritning_rubrik_574b.py` (3 tester):
- `test_rubrik_lahall_skala_1_100` — LAHALL (12,4 x 8,7), skala=None.
  Forvantar `s == 100` och `'skala 1:100'` i PDF-texten.
- `test_rubrik_jarven_auto_skala_eskaleras` — JARVEN-matten (17,5 x 27)
  med `auto_skala=True`. Forvantar `s != 100` och `'skala 1:<s>'` i PDF-
  texten samt att `'skala 1:100'` inte finns.
- `test_rubrikens_skala_matchar_namnrutans` — for bada fall verifieras
  att regex `r'skala\s+1:(\d+)'` (rubriken) och `r'1:(\d+)\s*\(A[34]\)'`
  (namnrutan) ger samma varde, lika med `s` fran generatorn.

Not: Specen antog `s == 125` for JARVEN 17,5 x 27 (fran 574-rapportens
observation). Faktisk auto-eskalering landar pa `1:150` eftersom
`1.36 * 27 * 1000 / 125 = 293.76 mm > 277 mm` (usable_h pa A3). Testen
asserterar darfor att rubrikens skala = namnrutans snarare an ett
hardkodat `1:125` — spec:et foreslog `'skala 1:125 for JARVEN-matten'`
pa fel grund. Rapporteras under Forslag.

pytest-slutrad:
```
================== 76 passed, 4 skipped, 5 warnings in 17.74s ==================
```

Korda tester (specens lista):
- `tests/test_planritning_rubrik_574b.py` (ny) — 3 passed
- `tests/test_planritning_574.py` — 4 passed
- `tests/test_planritning_565.py` — 13 passed
- `tests/test_planritning_namnruta_537.py` — 5 passed
- `tests/test_pdf_layout_370.py` — 40 passed, 4 skipped
- `tests/test_skala_pdf.py` — 13 passed

Nyckelord AOS i uppgift: `SAMLAT` — finns sist i rapporten.

## Forslag

- Spec 574b sade att `1:125` landar for JARVEN 17,5 x 27 med auto_skala.
  Det stammer inte pa dagens kod (`1:150` landar). Antingen uppdatera
  auto-eskaleringens trosklar, eller strik rubrikens antagande i 574b.
- Overvag att dokumentera vilken skala som ges for olika bbox i
  `docs/ref/frontend.md` (eller liknande) sa framtida pilotlistor inte
  ar avhangiga observations-ar fran en enskild rapport.

## HEAD

- HEAD lokalt (main): `314703b054dd63e246dd685519123affe95a552c`
- origin/main (efter push): `314703b054dd63e246dd685519123affe95a552c`
- VPS: ej kontrollerad (ingen deploy denna session)

SAMLAT: OK
