Session 562b — A-matt rattningar: NVI-hojd med genomforing, snygg A-matt/rokkanal i fasad, zip-planritning, forval Ja. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/562b_a_matt_rattningar.md (4208 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main; borja med git status (ren) och git log -1. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_a_matt_562.py, tests/test_skorsten_hojd_559.py (bara nya fall och utokad kallkodssparr; befintliga asserts behalls). Varje andrad rad redovisas.

Beteckningar:
AJP — orsak skorstenshojd
AJQ — fasadritningen
AJR — planritningen
AJS — frontend
AJT — bilder, tester, avslut

Nyckelord:
AJP: skorsten_over_nock_m
AJQ: Rökkanal (invändig, dold)
AJR: 2_Planritning.pdf
AJS: forval Ja
AJT: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/562b/rapport.md.
Rapportrad: AJP, AJQ, AJR, AJS, AJT
Sist i rapporten: HEAD lokalt (main), origin/main (VPS ej kontrollerad), sedan raden SAMLAT.
