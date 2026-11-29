# Session 670 — Skydd C2b: valet av fasadritning per rokkanal + fasadhint-texterna avgors pa servern i stallet for i eldstad.js. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BEB, BEC, BED, BEE, exakt de och inga andra.

## Bakgrund
Plan: output/kartlaggning_649/rapport.md avsnitt C2b (las det). C2a och C2c ar i produktion (73badda). eldUpdateRokkanal() i static/js/eldstad.js laser ELD_KOMMUNKRAV.fasadritning_niva_per_rokkanal och .fasad_text och avgor sjalv vad som visas (fasaduppladdning / skiss / bada) och bakar ihop hinttexterna ('Kommunen begar: ...', 'Har du ingen ritning: ...'). Servern har startklart/rules/fasad.py:fasadritning_niva_per_rokkanal(). Kunden ska se EXAKT samma sak som idag. Testmandat (LAGE.md) galler. Lardomar: hitta stallen med grep (radnummer i kartlaggningen ar gamla); parkera alltid med git diff origin/main.

## BEB — facit
1. git status ren pa main, git pull --ff-only.
2. For varje kommun med profil (11: 0115 0117 0123 0160 0162 0163 0186 0188 2321 2380 2580) och varje rokkanaltyp (invandig, utanpaliggande, befintlig) = 33 fall: kor den NUVARANDE JS-logiken (node, som output/korningar/666/gen_facit.js) med kommunkravet fran /api/actions/kommunkrav/<kod> (lokalt, TestClient) och spara utfallet (vad som visas + exakt hinttext) i tests/fixtures/fasadniva_670.json.
Nyckelord: facit.

## BEC — server och klient
1. Ny route (t.ex. POST /api/eldstad/fasadval {kommun_kod, rokkanal_typ}) bakom samma pilotsparr som /api/eldstad/konstruktionshandling, som returnerar {visa_upload, visa_skiss, hint_text, ...} byggt i en ny modul startklart/rules/fasadval.py ur fasad.py-logiken.
2. eldstad.js anropar routen och visar svaret; ingen niva-logik eller hinttext kvar i JS. Sluta lasa fasadritning_niva_per_rokkanal och fasad_text i klienten (nycklarna i kommunkrav-API:t far ligga kvar om befintliga API-tester kraver dem).
3. Cacheversion v=20261127j pa alla assets i static/index.html.
Nyckelord: fasadval.

## BED — tester
1. Ny tests/test_fasadval_670.py: modulen ger exakt facit for alla 33; routen 401 utan pilotkod, 200 med.
2. Utoka tests/test_js_regellogik.py med 'fasadritning_niva_per_rokkanal' och 'Kommunen beg' (ska inte finnas i static/js/).
3. Befintliga tester pa raden Tillatna testandringar som kraver logiken i JS eller synkron visning: skriv om till server/vantan pa svar, samma forvantade utfall. Faller test_regelgaranti_434 pa den nya modulen: andra INTE data/regler, STOPP och redovisa exakt vilka forekomster (Max beslutar).
4. Riktat: alla filer pa raden Tillatna testandringar. Sedan sviten EXAKT EN GANG: bash scripts/svit.sh 670. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
Nyckelord: passed.

## BEE — bild och commit
1. Skarmbilder (390 px, lokal server, MEJL_TRANSPORT=mock), steg med rokkanalval: en kommun med niva 'upload' och en med 'skiss' (valj ur facit), till output/korningar/670/. Las dem och skriv texten i rapporten.
2. Grona: commit pa main ('Ko 670: Skydd C2b fasadval pa servern') och git push origin main. Annars: git diff origin/main > output/parkerat_670/670.patch (+ nya filer), git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
