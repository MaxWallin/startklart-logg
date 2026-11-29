# 565i — Planritning: ta bort 565g:s genvag i _pil_resultat, andra test_pil_etikett_531 efter Max beslut. Bara main, ingen deploy.

Claude granskade 565g 2026-11-19 14:25 (SAMLAT: OK, main 4483b83). Fasadrattningarna ar bra (vinkel vid takfot med referenslinjer, vagrat '27°' utan bbox-linjer). Men i planritning_inomhus.py lagrar 565g for yttervagg-pilar 'start' och 'fot' i _pil_resultat som etikettens mittpunkt (degenererad pil) bara for att test_pil_etikett_531 ska ga igenom. Det ar att lura testet: _pil_resultat beskriver inte langre pilen. Testets regel 'etiketten hogst 0,6 m fran pilens mitt' galler inte langre for yttervaggspilar, eftersom Max 2026-11-19 08:50 beslutade att deras mattexter ska sta UTANFOR byggnaden. Max har godkant andringen av testforvantningen for just yttervaggspilarna.

## ALP — ta bort genvagen
- Aterstall _pil_resultat sa att 'start' och 'fot' ar pilens verkliga start (eldstadens kant/horn) och fot (ytterveggens insida) for alla pilar. Behall 565g:s ovriga andringar (fasad, _arrow_segs fran _alla_segs).
- Lagg etikettens position i ett eget falt (t.ex. 'etikett_xy') om testet eller annan kod behover den.
- grep efter alla anvandare av _pil_resultat (generator, routes/preview-API, frontend-JSON, tester) och redovisa fil:rad. Om nagon anvandare (t.ex. forhandsvisningen) laste start/fot efter 565g: bekrafta att de nu far ratt pil igen.

## ALQ — testforvantning for yttervaggspilar
- tests/test_pil_etikett_531.py: for pilar med typ yttervagg ersatts villkoret 'hogst 0,6 m fran pilens mitt' med: etiketten ligger utanfor byggnadens yttre kontur OCH hogst 0,6 m fran pilens fot (vaggpunkten) projicerat ut genom vaggen (dvs. i linje med pilen, utanfor vaggen). Innervaggspilar: villkoret oforandrat. Redovisa varje andrad rad.
- Inga andra testandringar.

## ALR — tester, avslut
- Kor samma grupper som 565g ALO (tests/test_fasad*.py, tests/test_planritning*.py, tests/test_pil*.py, tests/test_a_matt_562.py, tests/test_skorsten*.py, tests/test_pdf_layout_370.py tests/test_etiketter_overlapp_362.py tests/test_innervagg*.py tests/test_genomforing_410.py tests/test_nvi3000_407.py). Krav 0 failed. HELA SVITEN KORS INTE.
- Planritning Lahall med genomforing 1,5 m bort fran nock (150 dpi) till output/korningar/565i/bilder/ (ska se ut som 565g).
- Commit 'Planritning: pil_resultat ater korrekt, 531 yttervagg utanfor (565i)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/565i/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
