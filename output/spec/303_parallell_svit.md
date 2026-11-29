# Session 303 — Testsviten parallellt med pytest-xdist (mal: 10-15 min i stallet for ca 40). Ingen produktkod, ingen deploy.

Max 2026-10-27 (Godkanns): utred och infor parallell korning av hela sviten. Infors bara om resultatet ar lika gront som seriell korning. Ingen produktkod (startklart/, static/, data/) andras.

Las om den har filen efter varje kontextsammanfattning. Rapportera under XR, XS, XT, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den), med detta: hela sviten med nohup + disown (run_in_background ar sparrat) och sleep 500 + tail. pytest-xdist far installeras i projektets venv och laggas i requirements-dev (eller motsvarande testberoende), INTE i requirements.txt (Docker-bilden andras inte). Inget befintligt test andras, tas bort eller skippas; fixtures i tests/conftest.py far andras for att bli parallellsakra (portar, tmp-kataloger, server per process) — redovisa varje andring.

## XR — baslinje och matning
Krav output/ko/302/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main. Baslinje enligt CLAUDE.md. Lista vad i conftest/fixtures som delar resurser (lokal server pa port 8000, egna servrar pa fasta portar som 8792, filer i startklart/data, logs/, Neon-vakten, Playwright). Skriv BASLINJE.

## XS — parallellisering
1. Installera pytest-xdist, gor fixtures parallellsakra (t.ex. port per worker via worker_id, tmp per worker; tester som inte kan delas markeras serial och kors i en egen grupp med --dist loadgroup eller i en andra seriell korning).
2. Kor hela sviten med -n 4: tid och resultat. Kor sedan hela sviten seriellt som i dag: tid och resultat. Samma antal passed/skipped och 0 fel i bada = OK. Skillnad: redovisa varje test och STOPP (infor inte).
3. Ny rad i docs/ref/ko.md och specmallen: 'Hela sviten: python3 -m pytest tests/ -q -n 4 (...)'. Gor ocksa scripts/svit.sh som kor ratt kommando och skriver till /tmp/svit_<NNN>.log.
Nyckelord: xdist.

## XT — tester och avslut
Nytt test tests/test_svit_parallell_303.py: port-fixturen ger olika portar for olika worker_id. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 303 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 303)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 303 --bas <HEAD fran XR> sist; rapporten aven till output/korningar/303/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
