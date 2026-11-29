# Session 380 — Rattning av tva testfiler som deploy 379 stoppade pa (gammalt beteende som 376/377 tog bort). Dagtid pa main. Ingen deploy.

Bakgrund: deploy 379 STOPP i sviten (output/korningar/379/rapport.md): 4 failed — tests/test_frontend_sektioner.py:44 och :202, tests/test_innervagg_etikett_361.py:96 (2 fall). 376 tog bort sektionen 'Fastighet' i steg 2 och lade till Fasad i stegmataren (fem steg i kundflodet), 377 tog bort bokstaven A i steg 3 och planritningens PDF. Max 2026-11-03 16:50: teständringar for dessa justeringar Godkanns. Ingen produktkod andras.

Las om den har filen efter varje kontextsammanfattning. Rapportera under HR, HS, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/379/rapport.md, output/spec/376_steg2_stegmatare_granspunkter.md och output/spec/377_ingen_bokstav_a.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken. Hogst 60 rader per Write/Edit. INGEN produktkod (static/, startklart/) andras. Tillatna testandringar (bara de fallna kontrollerna, till det nya beteendet: ingen sektion Fastighet i steg 2 / fem steg i kundflodet / inget 'A' i PDF; ovriga kontroller i filerna kvar; inga nya skip): tests/test_frontend_sektioner.py, tests/test_innervagg_etikett_361.py. Visar ett fallet test i stallet ett riktigt fel (nagot som 376/377 inte avsag att andra): STOPP, ratta inte, redovisa. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## HR — rattning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa de fyra felen (pytest -q -rs med lokal server) och for varje: vad testet kontrollerar, vilken av 376/377 som andrade beteendet, och diffen. Kor sedan, lokal server, -q -rs: test_frontend_sektioner.py, test_innervagg_etikett_361.py, test_justeringar_376.py, test_ingen_a_377.py, test_zoom_dator_378.py, test_pdf_layout_370.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, inga nya skip. Grep dessutom i tests/ efter 'eld-fastighet-summary', 'Fastighet' i steg 2-kontext, '\'A\'' i PDF-textkontroller och 'elddf'/'eldd4' och lista ovriga traffar (andra inte) sa att deployens svit inte stoppar igen.
Nyckelord: RATTNING.

## HS — avslut
STATUS.md: '## Session 380 (2026-11-03) — Testrättning efter deploy 379' overst, 'Senast uppdaterad: 2026-11-03 (session 380)', under 20000 byte. Commit 'test(session380): tva testfiler till nytt beteende' + push main. spegla_docs.py. Servern stoppad. granska.py --session 380 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/380/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
