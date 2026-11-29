# Session 663 — Skydd C2a omtag 3: konstruktionshandling pa servern + utred test_sidnamn_532. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BDA, BDB, BDC, exakt de och inga andra.

## Bakgrund
661 (output/korningar/661/rapport.md - las den) STOPP: allt gront utom tests/test_sidnamn_532.py::test_c_hjalptext_syns_i_steg3_iphone_kf1 (hjalptexten 'Vanster och hoger...' har w=0,h=0 i steg 3, iPhone, kundflode). Testet har aldrig fallit forut. 661 lade till en POST mot /api/eldstad/konstruktionshandling vid sidladdning (eldKundflodeSidtexter) och asynkron visning av konstruktionshandling-sektionen - det kan paverka layouten i steg 3. Arbetet ligger i output/parkerat_651/661/ (661.patch + 3 nya filer). Testmandat (LAGE.md): faller ett test av annat skal an den avsedda andringen = regression -> ratta KODEN, inte testet.

## BDA — orsak
1. Finns output/ko/662/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only.
2. Kor test_sidnamn_532.py 3 ganger pa ren main (lokal server, MEJL_TRANSPORT=mock). Redovisa.
3. git apply --3way output/parkerat_651/661/661.patch, kopiera de 3 nya filerna. Kor test_sidnamn_532.py 3 ganger igen. Redovisa.
4. Slutsats: faller det bara med patchen = orsakat av C2a. Faller det aven pa ren main = instabilt test.
Nyckelord: orsak.

## BDB — rattning
- Orsakat av C2a: ratta static/js/eldstad.js (t.ex. sa att hjalptexten i steg 3 inte doljs/ritas om av konstruktionshandling-anropet eller sidtext-anropet) - testet andras inte. Kor test_sidnamn_532.py 3 ganger: alla grona kravs.
- Instabilt pa ren main: lagg en vantan i testet pa att elementet fatt layout (wait_for_function bredd > 0), samma forvantning. Kor 3 ganger.
Satt v=20261127g pa alla assets i static/index.html (nyare an 662).
Nyckelord: hjalptext.

## BDC — svit, bild och commit
1. Riktat: tests/test_sidnamn_532.py, tests/test_frontend_eldstad_behavior.py, tests/test_frontend_sektioner.py, tests/test_kh_kundflode_522.py, tests/test_konstruktionshandling_651.py, tests/test_produkter_api.py, tests/test_cacheversion_519.py.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 663. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
3. Skarmbilder (390 px): eldstad 600 kg och 200 kg invandig + steg 3 iPhone kundflode med hjalptexten, till output/korningar/663/.
4. Grona: commit pa main ('Ko 663: Skydd C2a konstruktionshandling pa servern') och git push origin main. Annars: spara git diff + nya filer till output/parkerat_651/663/, git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
