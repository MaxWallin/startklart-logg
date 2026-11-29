# 605 — Natt 2026-11-23: granska.py och granska_kort.py visar natt-grenens commits. Bara verktyg.

Nattsession (nattchatten 2026-11-23). Gren natt/2026-11-23, ALDRIG main. Bara scripts/granska.py, scripts/granska_kort.py och en rapport. Ingen andring i startklart/, static/, tests/, data/, docs/regler, config/, scripts/ko/ (bevakaren rors inte), hooken eller .claude/. Inga testandringar, inga nya testfiler. Ingen deploy, inga mejl, uvicorn/server.sh/svit.sh startas inte, HELA SVITEN KORS INTE, inget mot produktionen eller VPS, inget mot Neon. Lamna arbetskopian pa main, ren (ATB).

Bakgrund (backlog prio 3, natt 587): koen kor granska.py och granska_kort.py efter sessionen med HEAD = main, sa natt-grenens commits visas som '(inga)' i output/granskning/<NNN>.md och <NNN>_kort.md.

## ASZ — Gren
1. bash scripts/k.sh git status (ska vara ren; annars STOPP och redovisa). git fetch origin.
2. git checkout main && git pull --ff-only. Redovisa HEAD (vantat 49e740e eller senare).
3. git checkout -b natt/2026-11-23 && git push -u origin natt/2026-11-23. Finns grenen redan: git checkout natt/2026-11-23. Hanger push: STOPP.
4. git branch --show-current fore varje commit (ska vara natt/2026-11-23).

## ATA — Natt-gren i granskningen
1. Las scripts/granska.py och scripts/granska_kort.py hela. grep -rln 'granska.py\|granska_kort' tests/ scripts/ (redovisa beroenden; bevakaren anropar dem med --bas/--head-fore/--head-efter).
2. Baslinje FORE andring: kopiera output/granskning/603.md och 603_kort.md (om de finns) till output/korningar/605/backup/. Kor python3 scripts/granska.py --session 603 --bas 49e740e~3 --logg output/korningar/603/k.log och kopiera resultatet till output/korningar/605/fore_603.md. Kor python3 scripts/granska_kort.py --session 603 --head-fore 49e740e~3 --head-efter 49e740e och kopiera <603>_kort.md till output/korningar/605/fore_603_kort.md. Saknas k.log for 603: ta 602 i stallet (samma steg).
3. Ny hjalpfunktion i bada filerna (samma logik, kommentar '# Session 605: ...'): _natt_gren(session, head) -> las output/korningar/<session>/rapport.md om den finns; forsta traff pa regex r'natt/\d{4}-\d{2}-\d{2}'; prova git rev-parse --verify --quiet origin/<gren> och sedan <gren>; finns ref R och git rev-list --count <head>..R > 0: returnera R, annars None. Inga natverksanrop (ingen fetch).
4. granska.py: i _bygg_rapport bestams head = _natt_gren(session, 'HEAD') or 'HEAD'; _rubrik_git, _rubrik_nya_borttagna och _rubrik_tester_som_ersatter anvander bas..head i stallet for bas..HEAD (HEAD-raden visar rev-parse av head). Nar head inte ar 'HEAD': rad 'Gren: <R> (ur rapport.md, session 605-logik)' direkt under 'Bas:'. Utan traff: utdata BYTE FOR BYTE som fore.
5. granska_kort.py: i _rubrik_commits, efter att head_efter bestamts: R = _natt_gren(nnn, head_efter); finns R: head_efter = R och rad 'Gren: <R> (ur rapport.md)' forst under rubriken. Utan traff: utdata som fore.
6. python3 -m py_compile pa bada. Ren ASCII, enkla citattecken, inga kommentarer i try/except.
7. Regression: kor samma tva kommandon som i punkt 2 igen; diff mot fore_603.md / fore_603_kort.md ska vara tom (rapport.md for 603 namner ingen natt-gren med nya commits; gor den det: redovisa och valj en session utan). Aterstall sedan output/granskning/603.md och 603_kort.md fran backup (cmp mot backup ska vara tomt).
8. Kor testfilerna ur punkt 1 som namner granska med bash scripts/k.sh python3 -m pytest <fil> -q. Fallerar nagot: STOPP (andra inte testerna). git diff --stat: bara de tva skripten. Commit 'Natt: granskning visar natt-grenens commits (605)' + push origin natt/2026-11-23.

## ATB — Avslut och prov
1. bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q.
2. Skriv output/korningar/605/rapport.md med ASZ-ATA, varje fallet kommando med tid, Forslag sist (rapporten namner natt/2026-11-23).
3. git checkout main (ren, HEAD = origin/main). Prov pa main med natt-grenens skript utan att checka ut grenen: git show origin/natt/2026-11-23:scripts/granska.py > output/korningar/605/prov_granska.py och samma for granska_kort.py; kopiera dem till scripts/_prov605_granska.py och scripts/_prov605_granska_kort.py (ROT ska bli repo-roten), kor python3 scripts/_prov605_granska.py --session 605 --bas origin/main --inga-arkiv och python3 scripts/_prov605_granska_kort.py --session 605 --head-fore origin/main --head-efter HEAD. Bada ska visa 'Gren: origin/natt/2026-11-23' och commiten fran ATA 8. Ta sedan bort de tva _prov605-filerna (rm av egna filer ar tillatet; git status ska vara ren utom output/).
4. Lagg till i rapporten: provresultatet (citera Gren-raden och commitraden ur bada filerna), HEAD natt/2026-11-23, origin/natt/2026-11-23, origin/main, git branch --show-current (main), git status --short scripts/ (tomt), sedan raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
