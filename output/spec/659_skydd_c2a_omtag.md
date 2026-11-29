# Session 659 — Skydd C2a omtag: konstruktionshandling-beslutet till servern. Max Godkanns testandringar 2026-11-27. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BCN, BCO, BCP, BCQ, exakt de och inga andra.

## Bakgrund
651 (spec output/spec/651_skydd_c2a_konstruktionshandling.md, rapport output/korningar/651/rapport.md - las bada) stoppade pa 10 befintliga tester som kraver regeln i JS. Arbetet ligger i output/parkerat_651/: 651.patch (startklart/routes/eldstad.py, static/index.html, static/js/eldstad.js) + konstruktionshandling.py (-> startklart/rules/), konstruktionshandling_651.json (-> tests/fixtures/), test_konstruktionshandling_651.py (-> tests/). Patchen gjordes mot aefb0ac; main har sedan fatt 656-658 (658 andrar static/index.html och static/js/eldstad.js). Max har godkant att de 10 testerna skrivs om sa de vantar pa serverns svar / testar regeln pa servern:
tests/test_frontend_sektioner.py::test_konstruktionshandling_visas_vid_tung och ::test_konstruktionshandling_visas_vid_utanpaliggande;
tests/test_frontend_eldstad_behavior.py::test_kh_c6_latt_utanpaliggande_synlig, _byte_tillbaka_invandig_dold, _byte_tung_till_latt_dold, _manuellt_skriver_dold, _manuellt_tomt_blur_synlig, _manuellt_100kg_dold, _reset_dold;
tests/test_kh_kundflode_522.py::test_b_montor_tung_utanpaliggande_sec_synlig.
Inga andra befintliga tester far andras. Nyckeln tung_eldstad_kg i /api/produkter/eldstad/varumarken ligger KVAR (3 tester i test_produkter_api.py beror pa den).

## BCN — patch
1. Finns output/ko/658/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only.
2. git apply --3way output/parkerat_651/651.patch. Konflikt bara i cacheversionen i static/index.html: los genom att satta v=20261127c pa alla assets. Annan konflikt: git checkout -- ., STOPP. Kopiera de tre nya filerna till sina platser.
Nyckelord: patch.

## BCO — 400 bort ur JS
eldstad.js har kvar 'var _trosk = 400;' i bannertexten (kundflodet, vikt saknas). Gransen ska inte finnas i JS: lat servern ge bannertexten (t.ex. falt 'text' eller 'banner_text' fran /api/eldstad/konstruktionshandling, eller ett eget litet falt i samma route) och visa den. grep -n '400' static/js/eldstad.js: redovisa; ingen traff som viktgrans far finnas kvar. Lagg till ett test i tests/test_konstruktionshandling_651.py for bannertexten.
Nyckelord: trosk.

## BCP — testandringar
Skriv om de 10 testerna ovan: stat-testerna (grep i JS) kontrollerar i stallet att eldstad.js anropar /api/eldstad/konstruktionshandling och att servermodulen har regeln; Playwright-testerna vantar pa svaret (vanta pa natverkssvaret eller pa synlighet, inte fast sleep). Samma forvantade utfall (synlig/dold) som fore. Redovisa git diff tests/ per fil.
Nyckelord: forvantning.

## BCQ — svit, bild och commit
1. Riktat: de tre andrade testfilerna + tests/test_konstruktionshandling_651.py + tests/test_produkter_api.py + tests/test_cacheversion_519.py.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 659. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
3. Skarmbilder (lokal server, MEJL_TRANSPORT=mock, 390 px): eldstad 600 kg invandig (sektionen syns) och 200 kg invandig (dold) till output/korningar/659/.
4. Grona: commit pa main ('Ko 659: Skydd C2a konstruktionshandling pa servern') och git push origin main. Annars: spara git diff + nya filer till output/parkerat_651/659/, git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
