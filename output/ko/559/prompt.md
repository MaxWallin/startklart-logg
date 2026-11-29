Session 559 — Skorstenshojd: bort med gamla regeln nock + 1,0 m, sparrtest. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/559_skorstenshojd_nock_plus_1.md (3425 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: bara forvantningar som bygger pa gamla forvalet nock + 1,0 m for skorstenen (Max 2026-11-18), plus nya filen tests/test_skorsten_hojd_559.py. Varje andrad rad redovisas fore/efter.

Beteckningar:
AIP — kartlaggning
AIQ — rattning
AIR — sparrtest
AIS — bilder och tester
AIT — avslut

Nyckelord:
AIP: kartlaggning.md
AIQ: beslutstradet
AIR: test_skorsten_hojd_559
AIS: bilder
AIT: rapport.md

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/559/rapport.md.
Rapportrad: AIP, AIQ, AIR, AIS, AIT
Sist i rapporten: HEAD lokalt (main), origin/main (VPS ej kontrollerad).
