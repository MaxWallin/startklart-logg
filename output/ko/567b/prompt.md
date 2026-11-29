Session 567b — Skorstenshojd: sista resterna av gamla regeln bort. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/567b_skorsten_rester.md (3082 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_skorsten_bara_nvi_567.py tests/test_fasad_forhandsvisning.py tests/test_fasad_nvi3000_408.py tests/test_skorsten_hojd_559.py tests/test_nvi3000_407.py tests/test_fasadritning_tva_blad_501.py
Varje andrad testrad redovisas. Inga andra testfiler, inga nya skip.

Beteckningar:
AMG — ta bort
AMH — tester
AMI — bilder, avslut

Nyckelord:
AMG: skorsten_over_nock_m
AMH: passed
AMI: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/567b/rapport.md.
Rapportrad: AMG, AMH, AMI
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
