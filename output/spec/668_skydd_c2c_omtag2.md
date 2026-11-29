# Session 668 — Skydd C2c omtag 2: BFS/NVI-texterna pa servern + regelsparrens kanda forekomster (Max Godkanns 2026-11-27) + 2 testrattningar. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BDS, BDT, BDU, BDV, exakt de och inga andra.

## Bakgrund
667 (output/korningar/667/rapport.md) STOPP: hooken kraver godkannande-id _kanda_forekomster (filnamnsbaserat) - nu ratt i prompten. 667:s arbete inkl. rattade 472/618 ligger i output/parkerat_666/667.patch (diff mot origin/main) + de 4 nya filerna.
666 (output/korningar/666/rapport.md - las den) STOPP pa 3 tester. Arbetet ligger i output/parkerat_666/: 666.patch (git diff mot origin/main 7c8a882) + fasad_text.py (-> startklart/rules/), fasad_text_666.json (-> tests/fixtures/), test_fasad_text_666.py och test_js_regellogik.py (-> tests/). Max har 2026-11-27 godkant att de nya regelforekomsterna i startklart/rules/fasad_text.py laggs in i data/regler/_sparrar/kanda_forekomster.json (som 609). Testmandat (LAGE.md) galler for 472 och 618.

## BDS — patch
1. git status ren pa main, git pull --ff-only. git apply --3way output/parkerat_666/667.patch, kopiera fasad_text.py, fasad_text_666.json, test_fasad_text_666.py och test_js_regellogik.py fran output/parkerat_666/. Kontrollera att 472- och 618-rattningarna kom med (annars anvand kopiorna *_667.py). Konflikt: git checkout -- ., STOPP. Cacheversion v=20261127i (som i patchen).
Nyckelord: patch.

## BDT — kanda forekomster
Kor tests/test_regelgaranti_434.py och las vilka forekomster i startklart/rules/fasad_text.py som saknas. Lagg in exakt dem (samma format som befintliga poster, t.ex. 609:s) i data/regler/_sparrar/kanda_forekomster.json - inga andra poster andras. Redovisa diff. test_regelgaranti_434.py gront.
Nyckelord: kanda_forekomster.

## BDU — testrattningar
(Redan gjorda i 667.patch - kontrollera bara.) 1. tests/test_visa_skorsten_472.py::test_fasadsteget_las_rad_texter_oforandrade_i_js: testa att texterna kommer fran servern (startklart/rules/fasad_text.py / routens falt) i stallet for JS - samma texter.
2. tests/test_not_under_nock_618.py::test_monterings_rad_syns_ny_under_nock: injicera aven _eldFasadTexter (mynning_rad ur servermodulen for samma indata) eller vanta pa serverns svar - samma forvantade rad.
3. Riktat: tests/test_regelgaranti_434.py, tests/test_visa_skorsten_472.py, tests/test_not_under_nock_618.py, tests/test_fasad_text_666.py, tests/test_js_regellogik.py, tests/test_fasad_*.py, tests/test_not_*.py, tests/test_cacheversion_519.py.
Nyckelord: forvantning.

## BDV — svit, bild och commit
1. Sviten EXAKT EN GANG: bash scripts/svit.sh 668. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
2. Skarmbilder (390 px, lokal server, MEJL_TRANSPORT=mock): fasadforhandsvisning ny skorsten over nock och ny under nock (mynningsraden synlig) till output/korningar/668/. Las dem och skriv texten under bilden i rapporten.
3. Grona: commit pa main ('Ko 668: Skydd C2c BFS/NVI-texter pa servern') och git push origin main. Annars: git diff origin/main > output/parkerat_666/668.patch (+ nya filer), git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
