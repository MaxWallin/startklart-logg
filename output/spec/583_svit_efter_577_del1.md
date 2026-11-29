# 583 — Svitfel efter 577-582, del 1 (frontend-testerna). Main, ingen deploy.

Bakgrund: output/korningar/582/rapport.md: SVIT 4066/20 (main 0b24f7c). Sannolik orsak: 577 lade in genomforingssteget (eldWizStep('g')) mellan planritning och fasad, och 580-582 andrade stegmataren/CSS pa mobil (<=390 px etiketter bara aktiv). Testerna gick inte i min granskning av 577.

Regel: ar felet en verklig regression i produkten (t.ex. pilotrutan dold, nedladdningslankar saknas, varningar som ska synas syns inte): ratta PRODUKTEN, inte testet. Ar felet bara att testet hoppar over det nya steget eller forvantar gamla stegnummer/etiketter: ratta TESTET (ga via genomforingssteget: 'Ja, rakt ovanfor' + Nasta / eldStep3gNext). Redovisa per test vilket fall det ar, med fil:rad.

## APT — orsak och andring
- git status, git log --oneline -3 (main 0b24f7c eller senare).
- Kor var for sig: tests/test_frontend_eldstad_behavior.py, tests/test_frontend_pilot_j4.py, tests/test_frontend_klick.py (lokal server, MEJL_TRANSPORT=mock). For varje fallet test: orsak (vilken commit 18eb61a/7a1d2ba/3d23578/0b24f7c, git bisect eller git stash forbjudet - anvand git show/diff och lasning) och kategori produkt/test.
- Ratta enligt regeln ovan. Produktandringar: minsta mojliga, ingen andring av flodet som Max godkant (genomforingssteget, sex steg, etiketter bara aktiv pa mobil). Hoj ?v= till 20261121f om js/css andras.

## APU — tester, avslut
- Kor de tre filerna + tests/test_genomforing_steg_577.py + tests/test_stegmatare_rokkanal.py + tests/test_justeringar_376.py + tests/test_cacheversion_519.py. HELA SVITEN KORS INTE.
- Commit 'Svitfel efter genomforingssteget, del 1 (583)' och push. Rapport output/korningar/583/rapport.md med tabell test | orsak | kategori | atgard, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
