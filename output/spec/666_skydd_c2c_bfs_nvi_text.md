# Session 666 — Skydd C2c: BFS 2024:7-texten och NVI 3000/Premodul-mynningstexten byggs pa servern i stallet for i eldstad.js. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BDK, BDL, BDM, BDN, exakt de och inga andra.

## Bakgrund
Plan: output/kartlaggning_649/rapport.md avsnitt C2c (las det). C2a ar i produktion (d65af5a). I static/js/eldstad.js limmas idag BFS 2024:7-strangen (4 kap. 16 §, minsta hojd over tak, fall, tillverkarens anvisningar) och NVI 3000/Premodul-texten (mynning under nock) ihop av klienten ur _eldFasadNvi fran /api/eldstad/fasad_forhandsvisning (startklart/routes/eldstad.py). Radnumren i kartlaggningen ar gamla - hitta stallena med grep pa 'BFS 2024', 'NVI', 'Premodul', '_eldFasadNvi'. Kunden ska se EXAKT samma text som idag. Testmandat (LAGE.md): testforvantningar som bara foljer flytten (text i JS -> text fran servern, asynkron vantan) andras utan fraga; faller ett test av annat skal = regression, ratta koden.

## BDK — facit
1. git status ren pa main, git pull --ff-only.
2. For varje unikt fall av _eldFasadNvi (ny/befintlig/utanpaliggande, uppfyllt ja/nej, topp over/under nock, med/utan tillverkare) i scenarierna i tests/test_fasad_*.py och tests/test_not_under_nock_*.py: kor den NUVARANDE JS-logiken (node, som 651:s gen_facit.js) och spara exakt utdatatext till tests/fixtures/fasad_text_666.json.
Nyckelord: facit.

## BDL — server och klient
1. Ny modul startklart/rules/fasad_text.py som bygger samma texter ur samma indata. /api/eldstad/fasad_forhandsvisning lagger till falt med klar text (t.ex. bfs_text, mynning_text); oforandrade befintliga falt.
2. static/js/eldstad.js visar servertexterna i stallet for att bygga dem. Strangarna 'BFS 2024:7', 'NVI 3000', 'Premodul', '4 kap. 16' ska inte finnas kvar i static/js/ (grep, redovisa).
3. Cacheversion: v=20261127i pa alla assets i static/index.html.
Nyckelord: fasad_text.

## BDM — tester
1. Ny tests/test_fasad_text_666.py: servermodulen ger exakt facit for alla rader; routen returnerar falten.
2. Ny sparr tests/test_js_regellogik.py: static/js/*.js innehaller inte 'BFS 2024:7', 'NVI 3000', 'Premodul', 'ELD_TUNG_ELDSTAD_KG', 'TUNG_ELDSTAD'.
3. Befintliga tester (bara filerna pa promptens rad Tillatna testandringar) som greppar strangarna i JS: andra dem till att kontrollera servern/routen (redovisa diff per fil, samma forvantade text).
4. Riktat: nya testerna + alla tests/test_fasad_*.py, tests/test_not_*.py, tests/test_skorsten*.py, tests/test_cacheversion_519.py. Sedan sviten EXAKT EN GANG: bash scripts/svit.sh 666. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
Nyckelord: passed.

## BDN — bild och commit
1. Skarmbilder (390 px, lokal server, MEJL_TRANSPORT=mock): fasadforhandsvisning ny skorsten over nock, och befintlig under nock - texten under bilden synlig - till output/korningar/666/. Las dem och beskriv texten.
2. Grona: commit pa main ('Ko 666: Skydd C2c BFS/NVI-texter pa servern') och git push origin main. Annars: git diff origin/main > output/parkerat_666/666.patch (+ nya filer dit), git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
