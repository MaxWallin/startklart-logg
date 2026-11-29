# 565b — Planritning: mattexter utanfor byggnaden, A-mattet fritt. Bara main, ingen deploy.

Claude granskade 565 2026-11-19 09:35 (SAMLAT: OK, main ee99d4e). Bilder lasta: fasaden ar ratt (eldstad pa golvet, rokkanal fran eldstadens ovansida, A-matt i mattkedja under mark). Brandavstandet borta, teckenforklaringen ratt. Kvar i planritningen (planritning_med_amatt_1_5_*.png):
1. Lagespilarnas mattexter (5,6 m / 1,9 m) ligger kvar inne i planen (565 AKK AVVIKELSE: test_pdf_layout_370::test_pil_etikett_inom_inner).
2. Gron pil 1,9 m (soderut) gar parallellt och tatt intill A-mattet och rokkanalen; texten '1,9 m' tacker skorstenskvadraten; 'A-mått 1,50 m' ligger over den grona pilen. En bla linje syns tvars over eldstadssymbolen.
Max beslut 2026-11-19 08:50: grona pilar far ligga kvar i planen, mattexterna utanfor byggnaden; A-mattet ska vara tydligt. Detta godkanner andringen av testforvantningen i punkt AKN.

## AKN — mattexter utanfor
- Ateranvand 565:s reverterade 'placera_utanfor' (se git show ee99d4e och planritning_inomhus.py). Yttervaggspilarnas mattexter placeras utanfor byggnadens yttre kontur, i linje med pilens slutpunkt, i mattkedja med tunn hjalplinje fran ytterveggens insida ut till texten, gron farg. Innervaggspilar: oforandrat.
- Andra tests/test_pdf_layout_370.py::test_pil_etikett_inom_inner sa att yttervagg-etiketter forvantas UTANFOR byggnadens yttre polygon och innervagg-etiketter som i dag inom. Redovisa varje andrad rad. Inga andra andringar i den filen.

## AKO — A-mattet fritt
- Gron pil och A-matt far inte overlappa eller ga parallellt inom 0,3 m (ritskala): ar pilen mot ytterveggen i samma riktning som A-mattet, flytta pilens startpunkt till eldstadens kant pa motsatt sida av rokkanalen (sidoforskjutning) eller lat pilen borja vid eldstadens hörn sa att den ligger minst 0,3 m fran A-mattlinjen.
- 'A-mått 1,50 m' placeras pa den sida av A-mattlinjen dar inga pilar finns, utan overlapp med nagon linje, pil eller symbol.
- Skorstenskvadraten fri: ingen text over den. Etiketten 'Skorsten (genom tak)' med kort hanvisningslinje om den inte ryms bredvid.
- Ta bort den blaa linjen tvars over eldstadssymbolen (A-mattets andmarkering vid eldstaden ska ligga utanfor/vid symbolens kant, inte genom flamman).

## AKP — tester
- I tests/test_planritning_565.py (bara nya testfall): a) yttervagg-mattexter utanfor byggnadens bbox; b) ingen bbox for text overlappar skorstenskvadraten; c) 'A-mått'-textens bbox overlappar ingen gron pil.
- Kor test_planritning_565, test_pdf_layout_370, test_a_matt_562, test_etiketter_overlapp_362, test_planritning_namnruta_537, test_innervagg_etikett_361. HELA SVITEN KORS INTE. Faller ett annat befintligt test: andra det inte, redovisa och STOPP for den delen.

## AKQ — bilder, avslut
- Samma tre fall som 565 AKM (planritning + fasad blad 1 och 2) ur riktiga generate-flodets zip, 150 dpi, till output/korningar/565b/bilder/ + sammanfattning.json. Dessutom planritning for ett fall med eldstaden nara en innervagg om sadant testfall finns (annars hoppa).
- Commit 'Planritning: mattexter utanfor, A-matt fritt (565b)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/565b/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
