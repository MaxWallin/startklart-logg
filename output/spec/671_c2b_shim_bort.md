# Session 671 — Skydd C2b rest: ta bort reservvagen i eldFasadStegAktivt() (dynamisk ELD_KOMMUNKRAV-nyckel) sa att bara serverns svar styr. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BEF, BEG, BEH, exakt de och inga andra.

## Bakgrund
670 (output/korningar/670/rapport.md - las den) lade fasadvalet pa servern (11dd6bd) men beholl i static/js/eldstad.js en reservvag i eldFasadStegAktivt() som laser ELD_KOMMUNKRAV med en dynamiskt byggd nyckel (fasadritning_niva...), bara for att tests/test_fasad_forhandsvisning.py och tests/test_takform_mobil.py inte fick andras. Det ar regellogik kvar i klienten och kringgar sparrtestet - ska bort. Testmandat (LAGE.md): de tva testerna far andras sa de mockar /api/eldstad/fasadval eller satter _eldFasadval, samma forvantade utfall. Avvikelse i 670: sviten kordes tva ganger - har galler EXAKT EN GANG.

## BEF — reservvagen bort
1. git status ren pa main, git pull --ff-only.
2. Ta bort reservvagen; eldFasadStegAktivt() laser bara _eldFasadval. grep i static/js/ efter 'fasadritning_niva', 'niva_per_rokkanal', 'fasad_text' och strangkonkatenering som bygger dem: redovisa, inget kvar.
3. Utoka tests/test_js_regellogik.py: static/js/*.js innehaller inte 'niva_per_rokkanal' eller 'fasadritning_niva' (aven delstrang).
4. Cacheversion v=20261127k pa alla assets i static/index.html.
Nyckelord: reservvag.

## BEG — tester
1. tests/test_fasad_forhandsvisning.py och tests/test_takform_mobil.py: mocka /api/eldstad/fasadval (page.route) eller satt _eldFasadval innan steget, samma forvantade utfall. Redovisa diff.
2. Riktat: tests/test_fasad_forhandsvisning.py, tests/test_takform_mobil.py, tests/test_fasadval_670.py, tests/test_js_regellogik.py, tests/test_fasad_steg2.py, tests/test_frontend_eldstad_behavior.py, tests/test_cacheversion_519.py - fore sviten, rattas fore sviten.
3. Sviten EXAKT EN GANG: bash scripts/svit.sh 671. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355). Kor den inte igen aven om du rattar nagot efterat.
Nyckelord: passed.

## BEH — commit
Grona: commit pa main ('Ko 671: C2b reservvag bort ur eldstad.js') och git push origin main. Annars: git diff origin/main > output/parkerat_671/671.patch, git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
