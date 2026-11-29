# Session 289 — Hooken: Tillatna-raden med pytest-nodeid + sparr mot testskrivning via python/sed/redirect. Dagtid pa grenen natt/2026-10-27. Ingen deploy.

Max 2026-10-27 06:50: hooken dagtid pa gren och ihopslagning (Godkanns), prio 1 i dag. Bakgrund: 270 (2026-10-24) fick inte andra ett tillatet test med Edit eftersom Tillatna-raden angav pytest-nodeid (fil::test) och hooken bara jamfor filnamn; sessionen skrev i stallet testraden via python. Bada halen ska tas. Ingen produktkod (startklart/, static/, data/) andras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VV, VW, VX, VY, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/ko.md och hooken (leta med grep -rn 'Tillatna' scripts/ .claude/) forst. All korning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Radera eller gallra inget som specen inte namner. Inget befintligt test andras, tas bort eller skippas; nya tester i tests/test_hook_tillatna_289.py. Smutsig arbetskatalog eller opushade commits som inte ar sessionens egna: STOPP. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga, BARA grenen natt/2026-10-27, aldrig main. Avsluta utan fragor.

## VV — baslinje och gren
Krav output/ko/288/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). git switch -c natt/2026-10-27. Baslinje enligt CLAUDE.md. Visa med grep var hooken laser Tillatna-raden och hur den jamfor sokvagen. Skriv BASLINJE.

## VW — nodeid i Tillatna-raden
1. En post pa Tillatna-raden av formen 'tests/x.py::test_y' (aven '::Klass::test_y' och parametrar '[...]') ska tillata andring av filen tests/x.py (delen fore '::'). Flera poster separerade med komma eller mellanslag som i dag.
2. Utan Tillatna-rad eller med annan fil: sparren som i dag.
Nyckelord: nodeid.

## VX — sparr mot testskrivning via kommandon
I koade sessioner (samma villkor som hooken redan anvander for att kanna igen koade sessioner): Bash-kommandon som skriver till en fil under tests/ ska sparras om filen inte star pa Tillatna-raden. Fanga minst: omdirigering '>' eller '>>' till tests/..., 'tee tests/...', 'sed -i' pa tests/..., 'cp'/'mv' till tests/..., 'python'/'python3' med '-c' eller heredoc som innehaller open(... 'tests/...' med 'w'/'a') eller write_text/Path('tests/...'). Las-kommandon (cat, grep, pytest, python3 -m pytest tests/...) och nya filer som star pa Tillatna-raden eller ar sessionens egen nya testfil enligt specens regel (fil som inte fanns i HEAD vid start) ska fungera. Sammansatta kommandon delas upp som i 191. Meddelandet ska namna filen och regeln.
Nyckelord: tests/.

## VY — tester och avslut
tests/test_hook_tillatna_289.py: nodeid tillater filen; nodeid for annan fil tillater inte; sed -i, '>', tee, cp, python -c open(...'w') mot otillaten testfil sparras; pytest och cat tillats; samma kommandon mot tillaten fil tillats. Befintliga hooktester grona. Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_289.log 2>&1"' med Bash-verktygets run_in_background, vanta med upprepade forgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' foljt av tail pa loggen tills slutraden finns. Mal 0 fel; test som faller och gar vid isolerad omkorning = AVVIKELSE (instabilt) med namnet. docs/ref/ko.md: kort stycke om nodeid och kommandosparren. Commit pa grenen med STATUS.md i SAMMA commit ('## ⏳ Session 289 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 289)'), STATUS.md under 20000 byte, test_docs_storlek passerar. git push -u origin natt/2026-10-27. main orord (visa). Servern stoppad. granska.py --session 289 --bas <main-HEAD fran VV> sist; rapporten aven till output/korningar/289/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
