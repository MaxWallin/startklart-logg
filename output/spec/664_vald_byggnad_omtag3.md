# Session 664 — 647/648 omtag 3: Vald byggnad + BYA-text + inget registret i produktvalet. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BDD, BDE, exakt de och inga andra.

## Bakgrund
662 (output/korningar/662/rapport.md - las den) STOPP pa 2 tester (472:199, 472:214) som sedan rattades i output/parkerat_647_648/662.patch (kod + alla testandringar). Max har godkant testandringarna (2026-11-27) och testmandatet i LAGE.md galler. 663 (C2a) kors fore denna och kan ha andrat static/index.html och static/js/eldstad.js.

## BDD — patch och riktat
1. Finns output/ko/663/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only.
2. git apply --3way output/parkerat_647_648/662.patch. Kopiera output/parkerat_647_648/test_vald_byggnad_647.py och test_inget_register_648.py till tests/. Konflikt bara i cacheversionen: los dem. Satt alltid v=20261127h pa alla assets i static/index.html. Annan konflikt: git checkout -- ., STOPP.
3. Riktat: alla testfiler pa raden Tillatna testandringar. Faller ett test pa en kvarvarande registret-text: andra den raden (samma regel som 662), kor om riktat. Faller av annat skal: STOPP.
Nyckelord: patch.

## BDE — svit, bild och commit
1. Sviten EXAKT EN GANG: bash scripts/svit.sh 664. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
2. Skarmbild steg 1 Vald byggnad och steg 2 med vald eldstadsmodell (maattrutan syns, utan 'Ur registret') - 390 px, lokal server, MEJL_TRANSPORT=mock - till output/korningar/664/. Ateranvand garna e2e-flodet i tests/test_matt_ruta_189.py for att valja modell.
3. Grona: commit pa main ('Ko 664: Vald byggnad + BYA-text + inget registret i produktvalet (647/648)') och git push origin main. Annars: spara git diff + nya filer till output/parkerat_647_648/664/, git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
