# Session 323 — Ihopslagning av grenen natt/2026-10-29 (sessionerna 321 och 322) med main, efter UI-tester mot lokal server. Ingen deploy.

Morgonchatten 2026-10-30 enligt startfilen (nattregeln: morgonchatten slar ihop grenen nar allt ar gront). Claude har granskat 321 (604b8e9) och 322 (d21df4d) och godkant ihopslagningen MED villkoret att UI-testerna som 322 skippade (13 skipped, ingen server) forst gar grona med lokal server. Macen ar omstartad 2026-10-29 22:25. Ingen deploy, inga mejl, inga kommandon mot servern startklart.ai, mot Neon bara SELECT. Ingen kod andras utover ihopslagningen. Bevakaren och vakten startas INTE om i sessionen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AN, AO, AP, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/321/rapport.md och output/korningar/322/rapport.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop (se hur 319/320 startade den i output/korningar/320/k.log). Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Radera eller gallra inget som specen inte namner. Smutsig arbetskatalog eller opushade commits som inte ar sessionens egna: STOPP. Inget test andras, tas bort eller skippas. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga. Avsluta utan fragor. HELA SVITEN KORS INTE (beslut av Max 2026-10-27; sviten slar ut Macens webblasare, 308).

## AN — forkontroll och UI-tester pa grenen
Krav output/ko/321/KLAR och output/ko/322/KLAR. git fetch. Visa git log --oneline -6 for main, origin/main och origin/natt/2026-10-29, samt git merge-base main origin/natt/2026-10-29. Ar main inte forfader till grenen (fast-forward omojlig): STOPP, inget mer an AP. Baslinje enligt CLAUDE.md med --head <main-HEAD>. Skriv BASLINJE.
git switch natt/2026-10-29 (spara origin). Starta lokal server. Kor: bash scripts/k.sh python3 -m pytest tests/test_placering_zoner_ui_319.py tests/test_rattning_320.py tests/test_planritning_rum_ui_316.py tests/test_steg3_nara_yttervagg.py tests/test_stavning_322.py tests/test_placering_zoner_319.py tests/test_planritning_rum_316.py tests/test_integritet_kand_321.py tests/test_kontrollera_integritet.py tests/test_docs_storlek.py -q -rs. Krav: 0 failed OCH 0 skipped. Finns skipped: visa skalet (-rs). Skippas test for att servern eller Chrome saknas: kontrollera servern (/health lokalt), prova igen en gang. Kvarstar fel eller skipped: STOPP, ingen ihopslagning, bara AP. Test som faller och gar vid isolerad omkorning = AVVIKELSE (instabilt) med namnet. Stoppa servern.

## AO — ihopslagning
git switch main, git merge --ff-only origin/natt/2026-10-29. Undantag fran regeln om andra sessioners commits: 321:s och 322:s commits pa grenen far foras till main med fast-forward och pushas. Kontrollera med git diff --stat 0d08dc6 HEAD att inget under data/byggr/ andrats och att enda filen under startklart/ ar startklart/generators/planritning_inomhus.py. git push origin main. Visa HEAD = origin/main.
Nyckelord: fast-forward.

## AP — avslut
STATUS.md: '## Session 323 (2026-10-30) — Ihopslagning natt/2026-10-29 (321, 322) med main' overst, 'Senast uppdaterad: 2026-10-30 (session 323)', under 20000 byte (flytta aldsta sessionen till docs/status_arkiv.md vid behov), test_docs_storlek passerar; commit 'docs: ihopslagning natt/2026-10-29 (session 323)' + push main. spegla_docs.py. Servern stoppad. Grenen natt/2026-10-29 raderas INTE. granska.py --session 323 --bas <main-HEAD fran AN> sist; rapporten aven till output/korningar/323/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
