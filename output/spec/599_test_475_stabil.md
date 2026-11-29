# 599 — Deploy 598 STOPP: tests/test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator foll i svit fas B1. Orsak + stabilisering. Ingen deploy.

598 STOPP i forkontrollen (inget mot servern, produktion f90089d): svit 4116/1, enda fel ovan (rad_text 'Beräknas när eldstaden är placerad.' i st f text med 'taktäckningen', aktivt_steg eldp4f). Kant: 475 foll parallellt i 582 och i 589:s forsta korning, gron seriellt med KUNDFLODE=1-server (584, 585, 589). 589 andrade NVI-raden/varningen i static/js/eldstad.js (motivering). Gren main. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon.

## ARW — Orsak
1. git status ren, git pull --ff-only (HEAD 31c2aa2). Las testet (rad ca 180-245) och 589:s andringar i eldstad.js (git show ec7fbd0 -- static/js/eldstad.js): _eldFasadNvi, _eldFasadVisaSkorstenVarning, _eldFasadNollstallRader och var NVI-radens text satts.
2. Starta en KUNDFLODE=1-server (scripts/server.sh start som i 585 B1; bara om ingen lyssnar) och kor det fallande testet seriellt 5 ganger, sedan hela filen 3 ganger, sedan filen parallellt med -n 4 en gang (som svit.sh fas B1 kor den; las svit.sh). Redovisa varje slutrad.
3. Kor samma sak pa 488b1fc~1 = ec7fbd0~1 (fore 589) med git worktree i /tmp (aldrig git stash, aldrig checkout i arbetskopian): ar felet nytt med 589 eller fanns det fore? Redovisa.

## ARX — Ratta
- Ar det en regression fran 589 (NVI-raden nollstalls/skrivs over efter fasadsvaret): ratta i static/js/eldstad.js sa att radens text satts efter motiveringen och inte nollstalls av ett senare anrop; hoj ?v= (20261122c). Inga testandringar.
- Ar det timing i testet (fanns fore 589 eller bara parallellt): byt testets fasta vantan mot page.wait_for_function som vantar tills NVI-radens text innehaller 'taktäckningen' (timeout 15 s), samma forvantan som i dag. Inga andra testandringar.
- Efter rattning: punkt ARW 2 igen (5 seriellt, 3 x fil, 1 parallellt) - allt gront. Kor ocksa tests/test_fasadvarning_varfor_589.py och tests/test_frontend_kontrakt.py. Stang servern du startade. Hela sviten kors inte.

## ARY — Avslut
Commit 'Test 475 stabil / NVI-rad (599)' + push main. granska.py --session 599 --bas 31c2aa2. Rapport output/korningar/599/rapport.md: orsak (regression eller timing, med belagg), andring, slutrader, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, git worktree list (bara arbetskopian), lsof -ti:8000 -sTCP:LISTEN, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
