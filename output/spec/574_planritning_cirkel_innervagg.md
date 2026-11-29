# 574 — Planritning: rod streckad cirkel bort, texten 'Innervagg' ut ur rutan, planritning alltid PDF. Bara main, ingen deploy.

Bakgrund: Max 2026-11-20 17:40 (iPhone-test Taby, produktion 832b109): (2) den roda streckade cirkeln (gamla brandskyddsavstand-schablonen) syns kvar i planritningen - ta bort; (3) texten 'Innervagg' tar mycket plats i rutan - flytta ut. 572b (output/korningar/572b/rapport.md): for 0186 JARVEN 3 lades planritningen i zip som 2_Planritning.png i stallet for PDF.

## AOO — kartlaggning
- git status, git log --oneline -3 (main 62ad37a eller senare).
- Hitta (fil:rad) var den roda streckade cirkeln ritas i planritningen (planritning_inomhus.py eller annan generator, och i forhandsvisningen i static/js om den finns dar), var etiketten 'Innervagg' placeras, och varfor 0186 fick planritningen som PNG (vilken gren valjer PNG). Redovisa orsak.

## AOP — andringar
- Cirkeln bort overallt dar den ritas (PDF i zip och forhandsvisning). Inga andra mattlinjer, pilar eller avstand andras. Brandavstand ska inte aterinforas pa annat satt.
- 'Innervagg': etiketten placeras utanfor byggnaden/rutan langs innervaggen med kort hanvisningslinje eller som liten text intill vaggen, sa den inte tacker ritytan. Den far inte korsas av pilar eller matt (som test 362/531).
- Planritningen ska alltid vara PDF i zip (alla kommuner); ratta orsaken, inte genom att konvertera i efterhand om orsaken ar en gren for vissa kommuner.
- Luckans riktning andras INTE (Max beslut 2026-11-20).

## AOQ — tester, bilder, avslut
- Nya testfall i ny fil tests/test_planritning_574.py: a) ingen rod streckad cirkel i planritningens PDF (inga cirkulara bagar med rod farg); b) texten 'Innervägg' ligger utanfor byggnadens polygon och korsas inte av pil; c) planritningen i zip ar .pdf for 0160 LAHALL 12:9 och 0186 JARVEN 3.
- Befintliga tester som forvantar cirkeln: andra inte, redovisa och STOPP for den delen.
- Kor test_planritning_574, test_planritning_565, test_a_matt_562, test_etiketter_overlapp_362, test_pil_etikett_531, test_innervagg_etikett_361, test_innervagg_knappar_528b, test_planritning_namnruta_537, test_pdf_layout_370, test_kommunprofil_572. HELA SVITEN KORS INTE.
- Bilder ur riktiga generate-flodets zip (lokal server, MEJL_TRANSPORT=mock), 150 dpi, till output/korningar/574/bilder/: planritning Lahall med innervagg hoger 0,60 m och med genomforing 1,5 m, samt 0186 JARVEN 3. Oppna med Read och beskriv.
- Commit 'Planritning: cirkel bort, Innervagg-etikett utanfor, alltid PDF (574)' och push pa main. Rapport output/korningar/574/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
