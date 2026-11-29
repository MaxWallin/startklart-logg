Session 565g — Ritningar: ratta 6 regressioner fran 565-serien. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/565g_regressioner.md (3038 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: bara tests/test_fasadritning_tva_blad_501.py::test_501l_taklutningsbagen_vid_takfoten, och bara om ALM visar att det kraver en placering som Max beslut ersatter. Varje andrad rad redovisas. Ovriga testfiler andras inte.

Beteckningar:
ALM — orsak per test
ALN — ratta i koden
ALO — tester, bilder, avslut

Nyckelord:
ALM: test_501f
ALN: korsar
ALO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/565g/rapport.md.
Rapportrad: ALM, ALN, ALO
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
