# 574b — Planritningens rubrik visar vald skala (inte hardkodad 1:100). Bara main, ingen deploy.

Bakgrund: 574 (output/korningar/574/rapport.md, Forslag 1): planritning_inomhus.py:1292-1293 har 'skala 1:100' hardkodat i rubriken; nar auto_skala valjer 1:125 (0186 JARVEN 3) visar namnrutan 1:125 men rubriken 1:100.

## AOR — andring
- Rubriken anvander den skala som faktiskt anvands (samma varde som namnrutan). Inget annat andras.

## AOS — tester och avslut
- Ny fil tests/test_planritning_rubrik_574b.py: rubriken innehaller 'skala 1:100' for LAHALL och 'skala 1:125' for JARVEN-matten (17,5 x 27 m, auto_skala=True), och rubrikens skala = namnrutans.
- Kor test_planritning_rubrik_574b, test_planritning_574, test_planritning_565, test_planritning_namnruta_537, test_pdf_layout_370, test_skala_pdf. HELA SVITEN KORS INTE.
- Commit 'Planritning: rubrik med vald skala (574b)' och push pa main. Rapport output/korningar/574b/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
