# Session 519 — Cacheversion i index.html: ?v=20261109b -> ?v=20261113a sa att webblasare hamtar nya eldstad.js (512c doljer skorstens-DoP-uppladdningen nar has_dop). Max 2026-11-13: iPhone visar 'Prestandadeklaration skorsten (DoP)' for NVI 3000 trots att prod-koden doljer den; B-519 Godkanns (deploy i 520). Pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ACP, ACQ, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Bara static/index.html (enbart ?v=-vardena) och ny testfil tests/test_cacheversion_519.py. Inga befintliga tester andras; grep forst efter '20261109b' i tests/ — finns traffar: STOPP, redovisa.

## ACP — andring och test
Krav: output/ko/518 har KLAR (eller AVBRUTEN efter push). git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). grep -rn '?v=' static/*.html: lista. Byt varje '?v=20261109b' i static/index.html till '?v=20261113a' (och redovisa andra ?v=-varden i andra html-filer utan att andra dem). git diff: bara ?v=-rader. Ny tests/test_cacheversion_519.py: (1) alla ?v= i static/index.html har samma varde; (2) vardet (YYYYMMDD) ar >= datumet for senaste commit som rort static/js/ eller static/css/ (git log -1 --format=%cd --date=format:%Y%m%d -- static/js static/css; skippa testet med tydlig orsak om git saknas). Kor test_cacheversion_519, test_frontend_kontrakt, test_docs_storlek och tests/test_skorsten_ren_473.py (KUNDFLODE=1) + test_skorstenslista_ofiltrerad_512.py (KUNDFLODE=1). 0 failed.
Nyckelord: 20261113a.

## ACQ — avslut
STATUS.md '## Session 519 (2026-11-13) — Cacheversion 20261113a' overst, 'Senast uppdaterad: 2026-11-13 (session 519)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 519 --bas <HEAD fran ACP> sist; rapporten aven till output/korningar/519/rapport.md. Skriv ordet granska.
Nyckelord: granska.
