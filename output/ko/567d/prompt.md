Session 567d — Slutfor 567b: 9 fallande tester (ocommittade 567b-andringar finns i arbetskopian). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/567d_slutfor_567b.md (2579 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_fasadritning_y4.py tests/test_skorstenshojd_544.py tests/test_fasad_takbelaggning_326.py tests/test_genomforing_410.py tests/test_skorsten_bara_nvi_567.py tests/test_fasad_forhandsvisning.py tests/test_fasad_nvi3000_408.py tests/test_skorsten_hojd_559.py tests/test_nvi3000_407.py
Varje andrad testrad redovisas. I test_genomforing_410.py bara test_valmat_takbel_nara_valmningen_x_0_3. De sista fem filerna innehaller redan 567b:s ocommittade andringar och far inte andras mer. Inga andra testfiler, inga nya skip.

Beteckningar:
AMM — lage
AMN — ratta
AMO — tester, avslut

Nyckelord:
AMM: git status
AMN: test_y3b
AMO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/567d/rapport.md.
Rapportrad: AMM, AMN, AMO
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
