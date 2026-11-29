Session 560 — En utdatamapp (OUTPUT_DIR) + DB_POOL_TIMEOUT 30 s. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/560_output_dir_pool_timeout.md (2400 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main; borja med git status (ska vara ren efter 559b, annars STOPP). Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: nya filer tests/test_output_dir_560.py och tests/test_db_pool_timeout_560.py, samt forvantningar i befintliga tester som pekar ut den gamla andra mappen output/ for mock-mejl eller kund_lankar. Varje andrad rad redovisas fore/efter.

Beteckningar:
AIY — kartlaggning
AIZ — en mapp
AJA — DB_POOL_TIMEOUT
AJB — tester och avslut

Nyckelord:
AIY: kartlaggning.md
AIZ: config.OUTPUT_DIR
AJA: DB_POOL_TIMEOUT
AJB: rapport.md

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/560/rapport.md.
Rapportrad: AIY, AIZ, AJA, AJB
Sist i rapporten: HEAD lokalt (main), origin/main (VPS ej kontrollerad).
