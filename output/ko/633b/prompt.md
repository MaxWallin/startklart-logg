Session 633b - Rattning fore ny deploy: Request-parametern + cacheversion. Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/633b_rattning_request_cache.md (2174 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main; borja med git status - smutsig arbetskopia: STOPP. HEAD main ska vara e87cc3e, annars redovisa och fortsatt bara om skillnaden ar docs. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Lokal server bara via bash scripts/server.sh. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler och docs/regler rors inte. startklart/data/kommuner, data/byggr och requirements.txt rors inte; i static/ bara cacheversionen i index.html. Andras far bara startklart/routes/*.py (Request-signaturen) och static/index.html. Testfiler andras inte. Hela sviten kors EN gang via bash scripts/svit.sh 633b (nohup & disown + sleep i forgrunden), aldrig seriell pytest tests/. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AYK — rattning
AYL — prova
AYM — avslut

Nyckelord:
AYK: Request
AYL: SVIT RESULTAT
AYM: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/633b/rapport.md.
Rapportrad: AYK, AYL, AYM
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
