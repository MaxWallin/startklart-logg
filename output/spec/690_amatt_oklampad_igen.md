# Session 690 - 689 igen: applicera output/parkerat_689/689_diff.patch, diagnos av svitmiljon, svit EN gang. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGL, BGM, BGN, exakt de och inga andra.

## Bakgrund
689 STOPP: sviten 4163 passed / 21 failed / 10 errors / 404 skipped (687 en timme tidigare: 4584 / 0 / 10 skipped, samma kod forutom 689-diffen). Felen: 10 ERROR 'OKORDA MIGRATIONER ... 006_doktyp_produktblad.sql' och 21 FAILED (bl.a. test_rivning_ui_439 'live_server /health svarade inte inom 30 s'). 006 har varit okord sedan 600 och sviten har varit gron anda -> trolig miljoorsak (kvarstaende server pa porten, annan databas-URL i miljon, eller natverk). Migrationen kors INTE.

## BGL - diagnos (las-bar)
1. git status (ren), git log --oneline -1 (f75f165).
2. Lyssnande processer pa svitens portar: lsof -nP -iTCP -sTCP:LISTEN | grep -E 'python|uvicorn' (redovisa port + kommando, inga PID-atgarder, doda inget).
3. tail -80 /tmp/svit_689.log (eller den logg svit.sh skrev for 689) och output/korningar/689/svit.log: redovisa var forsta ERROR/skip-orsaken kom ifran (vilken fixture, vilken URL-vard maskerad som host:port utan losenord).
4. Hur valjer tests/conftest.py databasen och migrationskontrollen? Redovisa variabelnamn (inte varden) och om migrationskontrollen kraver lokal DB.
5. Bedom: miljofel (orsak X) eller kodfel. Hittas en kvarstaende server: STOPP (doda inget) och redovisa.
Nyckelord: diagnos.

## BGM - applicera och riktat
1. git apply --check output/parkerat_689/689_diff.patch, sedan git apply. Misslyckas: STOPP.
2. Kor riktat: tests/test_amatt_grans_687.py + tests/test_a_matt_562.py tests/test_fasad_a_matt_590.py tests/test_genomforing_steg_577.py tests/test_rattning_411.py tests/test_skorsten_hojd_559.py tests/test_planritning_565.py + tests/test_rivning_ui_439.py (ett av 689:s fallna). Redovisa slutrader.
Nyckelord: tester.

## BGN - svit och commit
1. Sviten EXAKT EN GANG: bash scripts/svit.sh 690. Redovisa SVIT RESULTAT.
2. Grona: commit 'Ko 689: A-matt mats fran oklampad placering' och push pa main. Inte grona: ingen commit, git checkout -- startklart/routes/eldstad.py tests/test_amatt_grans_687.py, STOPP, redovisa de fem forsta felens forsta felrad.
Nyckelord: SAMLAT.
