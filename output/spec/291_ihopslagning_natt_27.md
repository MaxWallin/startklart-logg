# Session 291 — Ihopslagning av grenen natt/2026-10-27 (session 290) med main. Ingen deploy.

Max 2026-10-27: hooken dagtid pa gren och ihopslagning (Godkanns). Claude har granskat 290 och godkant ihopslagningen. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Ingen kod andras utover ihopslagningen. Bevakaren och vakten startas INTE om i sessionen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WD, WE, WF, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och output/korningar/290/rapport.md forst. All korning via bash scripts/k.sh. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Radera eller gallra inget som specen inte namner. Smutsig arbetskatalog eller opushade commits som inte ar sessionens egna: STOPP. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga. Avsluta utan fragor.

## WD — forkontroll
Krav output/ko/290/KLAR. git fetch. Visa git log --oneline -5 for main, origin/main och origin/natt/2026-10-27, samt git merge-base main origin/natt/2026-10-27. Ar main inte forfader till grenen (fast-forward omojlig): STOPP, inget mer an WF. Baslinje enligt CLAUDE.md med --head <main-HEAD>. Skriv BASLINJE.

## WE — ihopslagning
git switch main, git merge --ff-only origin/natt/2026-10-27. Undantag fran regeln om andra sessioners commits: 290:s commits pa grenen far foras till main med fast-forward och pushas. Hela sviten: starta 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_291.log 2>&1 & disown"' (run_in_background ar sparrat), vanta med upprepade forgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' foljt av tail pa loggen tills slutraden finns. Mal 0 fel; test som faller och gar vid isolerad omkorning = AVVIKELSE (instabilt) med namnet; faller det igen: STOPP, ingen push. git push origin main. Visa HEAD = origin/main.
Nyckelord: fast-forward.

## WF — avslut
STATUS.md: '## ⏳ Session 291 (2026-10-27) — Ihopslagning natt/2026-10-27 (290) med main' overst, 'Senast uppdaterad: 2026-10-27 (session 291)', under 20000 byte, test_docs_storlek passerar; commit 'docs: ihopslagning natt/2026-10-27 (session 291)' + push main. spegla_docs.py. Servern stoppad. granska.py --session 291 --bas <main-HEAD fran WD> sist; rapporten aven till output/korningar/291/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
