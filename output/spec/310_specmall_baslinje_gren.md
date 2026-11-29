# Session 310 — Specmallen efter 2026-10-27/28 + requirements-dev + baslinje.py grenlage. Ingen deploy.

Claudes beslut (inom gransen: verktyg, kon och dokument). Max beslut 2026-10-27: vanliga sessioner kor bara berorda testfiler, hela sviten en gang i deploysessionen, dagtid direkt pa main. Lardomar 2026-10-28: hela sviten slar ut Playwright-Chrome (och Macens webblasare) mot internet tills Macen startas om (308, 309); requests-kontroller i deployen fungerar. Ingen produktkod (startklart/, static/, data/) andras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test andras, tas bort eller skippas.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YQ, YR, YS, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den). Kor INTE hela sviten; bara berorda testfiler + test_docs_storlek.

## YQ — baslinje
Krav output/ko/309/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## YR — specmall, requirements-dev, baslinje.py
1. docs/ref/ko.md, avsnittet om specmallen: (a) 'Vanliga sessioner kor bara berorda testfiler + test_docs_storlek; hela sviten bara i deploysessionen, med bash scripts/svit.sh <NNN> (nohup + disown, sleep 500 + tail; run_in_background ar sparrat).' (b) 'Dagtid arbetar sessioner direkt pa main; nattsessioner pa natt/<datum>.' (c) Deployspecar: 'Kontroller efter deploy gors forst med requests (GET /, fel pilotkod 401, generate utan cookie 401, e2e-kod admin false, generate 0160 med e2e-cookie ger zip); Chrome-preflight och e2e efterat; faller preflighten ar bara e2e AVVIKELSE.' (d) 'Efter hela sviten nar Playwright-Chrome inte internet forran Macen startats om (308/309); kor aldrig e2e mot produktionen efter sviten utan preflight.' Ta bort eller ersatt rader som sager motsatsen (t.ex. run_in_background, svit utan -n 4). CLAUDE.md far hogst en kort hanvisningsrad (under 30000 byte).
2. requirements-dev.txt: lagg till httpx, pdfplumber, pymupdf, playwright (en per rad, utan versioner; pytest-xdist kvar). requirements.txt och Dockerfile orora.
3. scripts/baslinje.py: grenlage — nar HEAD inte ar origin/main men git merge-base --is-ancestor origin/main HEAD lyckas (HEAD ligger fore origin/main pa samma linje) ska den godta det och skriva 'BASLINJE grenlage: HEAD fore origin/main' i stallet for att stoppa. Annars oforandrat. Nya tester tests/test_baslinje_gren_310.py (monkeypatcha git-anropen: HEAD == origin/main OK; HEAD fore origin/main OK grenlage; HEAD efter eller isar STOPP som idag).
4. Nya tester tests/test_ko_specmall_310.py: docs/ref/ko.md innehaller fraserna 'bara berorda testfiler', 'scripts/svit.sh', 'requests', 'startats om'; requirements-dev.txt innehaller de fem paketen; requirements.txt innehaller inte pytest-xdist.
Kor de nya testfilerna + tests/test_baslinje*.py + tests/test_svit_parallell_303.py + test_docs_storlek.
Nyckelord: merge-base.

## YS — avslut
Commit med STATUS.md i SAMMA commit ('## ⏳ Session 310 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 310)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 310 --bas <HEAD fran YQ> sist; rapporten aven till output/korningar/310/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
