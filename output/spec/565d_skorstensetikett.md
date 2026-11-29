# 565d — Planritning: etiketten 'Skorsten (genom tak)' fri fran grona pilar. Bara main, ingen deploy.

Claude granskade 565c 2026-11-19 11:00 (SAMLAT: OK, main 1945b09 = origin; AVBRUTEN efter rapport och push = ofarlig). Bilder lasta: fasaden ratt (vinkel 26,5° vid hoger takfot utanfor byggnaden, rokkanal 'schematisk' + monteringsanvisning i ANMARKNINGAR, eldstad pa golvet), planritningens lagespilar raka, mattexter utanfor. Kvar: i planritning_med_amatt_1_5_bort_fran_nock.png korsar den grona pilen mot sodervaggen etiketten 'Skorsten (genom tak)' (bokstaven S). Max har godkant planritningens tydlighet (2026-11-19 08:50).

## AKW — etikettplacering
- Hitta (fil:rad) var 'Skorsten (genom tak)' placeras i planritning_inomhus.py.
- Valj placering bland kandidater (hoger, vanster, under, over om skorstenskvadraten, med kort hanvisningslinje vid behov) och ta forsta som inte overlappar nagon gron pil, A-mattlinje/text, rokkanal, eldstadssymbol, teckenforklaring eller byggnadens ytterlinje. Samma kandidatregel aven for 'A-mått X,XX m'-texten om den overlappar nagot.

## AKX — tester, bilder, avslut
- Nytt testfall i tests/test_planritning_565.py (bara nya testfall): ingen textbbox i planritningen overlappar nagon gron pil-linje (Line2D/FancyArrow-segment) for fallen utan genomforing, mot nock, bort fran nock.
- Kor test_planritning_565, test_a_matt_562, test_pdf_layout_370, test_etiketter_overlapp_362, test_planritning_namnruta_537, test_innervagg_etikett_361. HELA SVITEN KORS INTE. Faller ett befintligt test: andra det inte, redovisa och STOPP for den delen.
- Samma tre fall som 565c AKV (fasad blad 1 och 2 + planritning) ur riktiga generate-flodets zip, 150 dpi, till output/korningar/565d/bilder/ + sammanfattning.json.
- Commit 'Planritning: skorstensetikett fri fran pilar (565d)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/565d/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
