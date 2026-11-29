# Session 661 — Skydd C2a omtag 2: konstruktionshandling pa servern, med alla berorda test_kh_c6-tester. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BCU, BCV, BCW, exakt de och inga andra.

## Bakgrund
659 (output/korningar/659/rapport.md - las den) STOPP: allt klart utom 2 befintliga tester med samma orsak som de 7 omskrivna (regeln svarar nu asynkront fran servern): tests/test_frontend_eldstad_behavior.py::test_kh_c6_tung_invandig_synlig och ::test_kh_c6_manuellt_450kg_synlig. Arbetet ligger i output/parkerat_651/659/ (659.patch = kod + testandringar, plus konstruktionshandling.py -> startklart/rules/, konstruktionshandling_651.json -> tests/fixtures/, test_konstruktionshandling_651.py -> tests/). Mandat (Max 2026-11-27, LAGE.md): testforvantningar som foljer en godkand andring andras utan fraga; faller ett test av annat skal = regression, ratta koden. 660 (647/648) kors fore denna och andrar static/index.html och static/js/eldstad.js.

## BCU — patch
1. Finns output/ko/660/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only.
2. git apply --3way output/parkerat_651/659/659.patch. Konflikt bara i cacheversionen i static/index.html: satt v=20261127e pa alla assets (aven utan konflikt: cacheversionen ska vara nyare an 660:s). Annan konflikt: git checkout -- ., STOPP. Kopiera de tre nya filerna.
Nyckelord: patch.

## BCV — asynkron vantan i alla test_kh_c6
Gor som 659:s forslag (b): lat hjalpfunktionen _setup_register (eller motsvarande) i tests/test_frontend_eldstad_behavior.py vanta pa svaret fran /api/eldstad/konstruktionshandling, eller anvand _vanta_kh(page, True/False) i de 2 kvarvarande testerna. Samma forvantade utfall (synlig/dold) som fore. Ingen fast sleep. Redovisa git diff tests/.
Nyckelord: forvantning.

## BCW — svit, bild och commit
1. Riktat: tests/test_frontend_eldstad_behavior.py, tests/test_frontend_sektioner.py, tests/test_kh_kundflode_522.py, tests/test_konstruktionshandling_651.py, tests/test_produkter_api.py, tests/test_cacheversion_519.py.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 661. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355). Faller ett test som greppar 'registret' eller Vald byggnad: det ar 660:s omrade - redovisa, STOPP.
3. Skarmbilder (lokal server, MEJL_TRANSPORT=mock, 390 px): eldstad 600 kg och 200 kg invandig till output/korningar/661/.
4. Grona: commit pa main ('Ko 661: Skydd C2a konstruktionshandling pa servern') och git push origin main. Annars: spara git diff + nya filer till output/parkerat_651/661/, git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
