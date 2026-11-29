Session 559b — Skorstenshojd rester: utanpaliggande, frontend-fallback, testrader. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/559b_skorstenshojd_rester.md (2282 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_hojdreglage_449.py, tests/test_tak_fyllning_556.py, tests/test_skorsten_hojd_559.py, samt forvantningar i andra testfiler som bygger pa gamla forvalet skorsten_over_nock_m = 1,0 (Max 2026-11-18). Varje andrad rad redovisas fore/efter.

Beteckningar:
AIU — utanpaliggande
AIV — frontend-fallback
AIW — testrader
AIX — tester och avslut

Nyckelord:
AIU: _berakna_nvi_info
AIV: eldFasadVisaJustera
AIW: test_hojdreglage_449
AIX: rapport.md

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/559b/rapport.md.
Rapportrad: AIU, AIV, AIW, AIX
Sist i rapporten: HEAD lokalt (main), origin/main (VPS ej kontrollerad).
