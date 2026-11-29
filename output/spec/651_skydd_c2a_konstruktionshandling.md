# Session 651 — Skydd C2a: beslutet 'Konstruktionshandling tillkommer' (tung eldstad / utanpaliggande) flyttas fran eldstad.js till servern. Metod som 638. Pa main, ingen deploy. Kunden ser ingen skillnad.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBV, BBW, BBX, BBY, exakt de och inga andra.

## Bakgrund
output/kartlaggning_649/rapport.md (C2a): static/js/eldstad.js rad 7 `ELD_TUNG_ELDSTAD_KG = 400` och rad ca 438-461 `eldUpdateKonstruktionshandling()` avgor i webblasaren om 'Konstruktionshandling tillkommer' visas (vikt > 400 kg eller utanpaliggande). Servern har startklart/rules/produktdata.py (TUNG_ELDSTAD_KG, tung_eldstad_for()) och routes/produkter.py:136 skickar 'tung_eldstad_kg' till klienten. Forebild: 638 (output/korningar/638/rapport.md, tests/fixtures/rivning_klassning_638.json, POST /api/rivning/klassificera med pilotsparr). OBS: arbetskatalogen ska vara ren (aefb0ac); output/parkerat_647_648/ rors inte.

## BBV — facit
1. git status ren (annat an output/): annars STOPP. Las eldUpdateKonstruktionshandling och allt den anropar/laser (DOM-falt, ELD_* konstanter). Redovisa indata och alla utfall (synlighet + exakt text).
2. Bygg facit ur OFORANDRAD klientlogik (kor JS i node eller Playwright mot lokal server med MEJL_TRANSPORT=mock): vikt_kg i {tomt, 0, 200, 399, 400, 400.5, 401, 600}, rokkanal_typ i {befintlig, invandig, utanpaliggande} plus ev. andra indata funktionen laser (alla kombinationer). Spara tests/fixtures/konstruktionshandling_651.json.
Nyckelord: facit.

## BBW — server och klient
1. Servermodul (startklart/rules/ eller utoka produktdata.py) som ger exakt facit. Route POST /api/eldstad/konstruktionshandling med samma pilotsparr som /api/rivning/klassificera (401 utan pilotkod; se 631/638). Svar: {visa: bool, text: str}.
2. eldstad.js anropar routen (debounce som ovriga anrop, felfall: dolj rutan, inget kraschar). ELD_TUNG_ELDSTAD_KG och sjalva regeln tas bort ur JS. Om 'tung_eldstad_kg' i /api/produkter/eldstad/varumarken inte langre anvands av klienten: ta bort nyckeln ur svaret (grep static/ forst).
3. Cacheversion hojs (tests/test_cacheversion_519.py).
Nyckelord: konstruktionshandling.

## BBX — tester
1. Ny tests/test_konstruktionshandling_651.py: servermodulen ger exakt facit for alla rader; routen 401 utan pilotkod, 200 med (TestClient som i test_rivning_klass_638.py); static/js/eldstad.js innehaller inte '400' som viktgrans eller 'TUNG_ELDSTAD'.
2. Kor riktat: den nya filen + tests/test_rivning_klass_638.py + tests/test_skydd_631.py + tests/test_skydd_632.py + alla tests/*.py som innehaller 'konstruktionshandling', 'tung_eldstad' eller 'TUNG_ELDSTAD' (grep -il) + tests/test_cacheversion_519.py. Fallerar ett BEFINTLIGT test for att det kraver regeln i JS eller nyckeln i API-svaret: andra INTE testet, STOPP for commit, redovisa testnamn och rad.
3. Hela sviten EXAKT EN GANG (bash scripts/svit.sh 651). Krav: failed == 0 eller bara kanda instabila (362, 475, 463, 355) grona vid seriell omkorning.
4. Playwright mot lokal server (mock): valj eldstad 600 kg -> rutan 'Konstruktionshandling tillkommer' syns med samma text som fore; 200 kg invandig -> syns inte. Skarmbild output/korningar/651/tung.png (las med Read).
Nyckelord: passed.

## BBY — avslut
Commit pa main med 651 i meddelandet, push. git status ren. Rapport output/korningar/651/rapport.md med git show --stat --format= for commiten/commitarna.
Nyckelord: SAMLAT.
