# Session 461 — Rattning efter 459: (A) rivningsbannerns rubrik sager fortfarande 'Kontakta kommunen' nar area saknas, (C) rivningens kontrollplan visar 'Täby Lahall 12:9' utan a-ring/a-prick. Dagtid pa main. Ingen deploy.

Granskning av Claude (bilder output/e2e_459/, main 2839bfb):
- rivning_utan_area.png: rubrik 'Kontakta kommunen', brodtext 'Välj byggnad på kartan eller ange byggnadsarea.' — Max B-1109-1 var att bannern byts, inte bara brodtexten (titles[okand] i static/js/rivning.js).
- kontrollplan_rivning_sida1.png: 'Fastighet: Täby Lahall 12:9' (eldstadens: 'Täby Lahäll 12:9').
Rattning inom godkand riktning (Max B-1109-1 2026-11-09). Hooken (scripts/hooks/) och rivningens underrubrik rors INTE i denna session (vantar pa Max). Bock, kallrad och firmanamn ar godkanda i 459 och rors inte.

Las om den har filen efter varje kontextsammanfattning. Rapportera under TK, TL, TM, exakt de och inga andra.

## Regler
- Som output/spec/459_kontrollplan_firma_bock_rivningstext.md ## Regler. Las output/korningar/459/rapport.md forst.
- scripts/hooks/, .claude/ och data/regler rors inte.

## TK — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, 2839bfb eller senare). Visa titles och token-logik for 'okand' i static/js/rivning.js och var rivningens fastighetsbeteckning byggs i kontrollplanen (startklart/generators/kontrollplan_rivning.py) — kommer 'Lahall' fran bilder.py-indata i 459 eller fran koden? Skriv BASLINJE.
Nyckelord: BASLINJE.

## TL — rattning
A. Nar area saknas (0/tom, detaljplan ja/nej): bannerns rubrik blir 'Välj byggnad på kartan eller ange byggnadsarea' och samma mening visas inte en gang till i brodtexten (brodtexten tom eller utelamnad). 'Vet ej' om detaljplan behaller rubriken 'Kontakta kommunen'. Samma ikon som i dag.
C. Kommer 'Lahall' fran koden: rattning sa att beteckningen visas med å/ä/ö som i eldstadens kontrollplan. Kom den fran 459:s bilder.py-indata: ingen kodandring, men bilderna i denna session tas med 'LAHÄLL 12:9' via riktiga flodet.
Nyckelord: rubrik.

## TM — tester, bilder, avslut
Kor test_firma_bock_459, test_rivning_ui_439, test_rivning_lagrum_436, test_rivning_area_449, test_kontrollplan_layout_450, test_kontrollplan_facit_406, test_regelgaranti_434, test_kundguide_rivning_244, test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_461/: rivning_utan_area.png (bannern, lokal server, Leaflet mockad), rivning_vet_ej.png (bannern 'Kontakta kommunen'), kontrollplan_rivning_sida1.png (120 dpi, LAHÄLL 12:9 via riktiga flodet). Oppna med Read och beskriv rubrik, brodtext och fastighetsraden ordagrant.
Commit med STATUS.md i SAMMA commit ('## Session 461 (2026-11-09) — Rattning efter 459' overst, 'Senast uppdaterad: 2026-11-09 (session 461)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 461 --bas <HEAD fran TK, alla 40 tecken> sist; rapporten aven till output/korningar/461/rapport.md. Skriv ordet granska.
Nyckelord: granska.
