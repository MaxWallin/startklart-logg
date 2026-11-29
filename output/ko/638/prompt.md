Session 638 - Skydd del C1: rivningens klassning till servern. Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/638_skydd_c1_rivning_till_servern.md (2499 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main; borja med git status - smutsig arbetskopia: STOPP. HEAD main ska vara origin/main; redovisa git log -1. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Lokal server bara via bash scripts/server.sh. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler och docs/regler rors inte. startklart/data/, data/byggr och requirements.txt rors inte. I static/ far bara rivning.js och cacheversionen i index.html andras. Nya filer: startklart/rules/rivning_klass.py, route i startklart/routes/rivning.py, tests/test_rivning_klass_638.py, tests/fixtures/rivning_klassning_638.json, output/korningar/638/facit.mjs. Hela sviten kors EN gang via bash scripts/svit.sh 638 (nohup & disown + sleep i forgrunden), aldrig seriell pytest tests/. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: nya filer tests/test_rivning_klass_638.py och tests/fixtures/rivning_klassning_638.json (inga andra testfiler)

Beteckningar:
BAL — facit
BAM — servern
BAN — prova
BAO — avslut

Nyckelord:
BAL: facit
BAM: klassificera
BAN: SVIT RESULTAT
BAO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/638/rapport.md.
Rapportrad: BAL, BAM, BAN, BAO
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
