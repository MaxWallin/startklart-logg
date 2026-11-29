# Session 314 — Ihopslagning av grenen natt/2026-10-28 (sessionerna 312 och 313) med main. Ingen deploy.

Morgonchatten 2026-10-29 enligt startfilen (nattregeln: morgonchatten slar ihop grenen nar allt ar gront). Claude har granskat 312 (c9b7c46) och 313 (b19a210) och godkant ihopslagningen. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Ingen kod andras utover ihopslagningen. Bevakaren och vakten startas INTE om i sessionen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZC, ZD, ZE, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/312/rapport.md och output/korningar/313/rapport.md forst. All korning via bash scripts/k.sh. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Radera eller gallra inget som specen inte namner. Smutsig arbetskatalog eller opushade commits som inte ar sessionens egna: STOPP. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga. Avsluta utan fragor. HELA SVITEN KORS INTE (beslut av Max 2026-10-27: bara berorda tester; sviten slar ut Macens webblasare, 308).

## ZC — forkontroll
Krav output/ko/312/KLAR och output/ko/313/KLAR. git fetch. Visa git log --oneline -5 for main, origin/main och origin/natt/2026-10-28, samt git merge-base main origin/natt/2026-10-28. Ar main inte forfader till grenen (fast-forward omojlig): STOPP, inget mer an ZE. Baslinje enligt CLAUDE.md med --head <main-HEAD>. Skriv BASLINJE.

## ZD — ihopslagning
git switch main, git merge --ff-only origin/natt/2026-10-28. Undantag fran regeln om andra sessioners commits: 312:s och 313:s commits pa grenen far foras till main med fast-forward och pushas. Berorda tester (samma som 312 korde): bash scripts/k.sh python3 -m pytest tests/test_hook_rapport.py tests/test_hook_tillatna_290.py tests/test_hook_tvabokstav.py tests/test_sparra_kommando.py tests/test_sparra_tester.py tests/test_sparra_verktyg_245.py tests/test_hook_utokad_312.py tests/test_docs_storlek.py -q. Mal 0 fel (312 hade 148 passed); test som faller och gar vid isolerad omkorning = AVVIKELSE (instabilt) med namnet; faller det igen: STOPP, ingen push. Kontrollera med git diff --stat 3a8d720 HEAD att inget under startklart/ eller data/byggr/ andrats. git push origin main. Visa HEAD = origin/main.
Nyckelord: fast-forward.

## ZE — avslut
STATUS.md: '## Session 314 (2026-10-29) — Ihopslagning natt/2026-10-28 (312, 313) med main' overst, 'Senast uppdaterad: 2026-10-29 (session 314)', under 20000 byte (flytta aldsta sessionen till docs/status_arkiv.md vid behov), test_docs_storlek passerar; commit 'docs: ihopslagning natt/2026-10-28 (session 314)' + push main. spegla_docs.py. Servern stoppad. Grenen natt/2026-10-28 raderas INTE. granska.py --session 314 --bas <main-HEAD fran ZC> sist; rapporten aven till output/korningar/314/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
