# Session 691 - Neon-tid i testmiljon (las-bar diagnos) + 689-patchen och svit EN gang om miljon ar frisk. Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGO, BGP, BGQ, exakt de och inga andra.

## Bakgrund
689 och 690 STOPP av samma miljofel: in-process live_server (startklart.server:app) svarar inte pa /health inom 30 s; Page.goto 60 s timeout. 690:s bedomning: lifespan kor kolla_migrationer() mot Neon fore /health. 687 (svit ca 07:00Z) var gron med samma kod. 689-patchen (output/parkerat_689/689_diff.patch) ar riktat gron (86 passed). Ingen andring av conftest, fixtures, timeouts eller tester i denna session. .env lases aldrig (inte heller variabelnamn).

## BGO - diagnos (las-bar)
1. Tre ganger, med 20 s mellanrum: tid for att importera startklart.db och kora kolla_migrationer() (eller den funktion lifespan anropar; las startklart/server.py) i en python3-process: skriv ut sekunder och om den kastade (bara undantagets klassnamn + forsta 80 tecken, maskera vardnamn/URL).
2. bash scripts/k.sh python3 -m pytest -q tests/test_rivning_ui_439.py: redovisa slutraden och tid.
3. Bedom: frisk (alla tre under 10 s OCH 439 gron) eller inte frisk.
Nyckelord: neontid.

## BGP - applicera och riktat (bara om frisk)
Inte frisk: hoppa over BGP och BGQ, STOPP, Status for BGP/BGQ: EJ KORD (miljo).
Frisk: git apply --check + git apply output/parkerat_689/689_diff.patch; kor riktat test_amatt_grans_687.py + de sex filerna fran 690 + test_rivning_ui_439.py. Inte grona: git checkout -- startklart/routes/eldstad.py tests/test_amatt_grans_687.py, STOPP.
Nyckelord: tester.

## BGQ - svit och commit
Sviten EXAKT EN GANG: bash scripts/svit.sh 691. Grona: commit 'Ko 689: A-matt mats fran oklampad placering' och push pa main. Inte grona: git checkout -- de tva filerna, STOPP, redovisa de fem forsta felens forsta felrad och om de ar samma live_server/Page.goto-timeout.
Nyckelord: SAMLAT.
