Session 562 — A-matt: genomforing i tak pa annat stalle an ovanfor eldstaden, streckad invandig rokkanal. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/562_a_matt_genomforing.md (4206 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main; borja med git status (ren) och git log -1. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_a_matt_562.py. Befintliga tester andras inte.

Beteckningar:
AJH — kartlaggning
AJI — indata och berakning
AJJ — frontend steg 3
AJK — ritningar
AJL — tester och avslut

Nyckelord:
AJH: kartlaggning.md
AJI: genomforing_x_m
AJJ: Genomforing i tak
AJK: Rokkanal (invandig, dold)
AJL: test_a_matt_562

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/562/rapport.md.
Rapportrad: AJH, AJI, AJJ, AJK, AJL
Sist i rapporten: HEAD lokalt (main), origin/main (VPS ej kontrollerad).
