Session 623 — Luleå/Åre: konstruktionshandling i profilerna 2580/2321, kontroll Åre DoP rokror, fastighetsnamn ur Lantmateriet. Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/623_lulea_are_kh_fastighetsnamn.md (3025 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main; borja med git status - smutsig arbetskopia: STOPP. HEAD main ska vara 9a16460, annars redovisa och fortsatt bara om skillnaden ar docs. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Lokal server bara via bash scripts/server.sh. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler och docs/regler rors inte. I startklart/data/kommuner far BARA 2580.json och 2321.json andras, och bara enligt specen. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_fastighetsnamn_lm_623.py, tests/test_kommunprofil_2580_596.py, tests/test_kommunprofil_2321_615.py, tests/test_grundprofil_620.py

Beteckningar:
AWL — konstruktionshandling
AWM — fastighetsnamn
AWN — prova
AWO — avslut

Nyckelord:
AWL: konstruktionshandling
AWM: Lahäll
AWN: passed
AWO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/623/rapport.md.
Rapportrad: AWL, AWM, AWN, AWO
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
