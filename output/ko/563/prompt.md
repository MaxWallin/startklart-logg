Session 563 — Svit gron igen: MEJL_TRANSPORT=mock i hela sviten + kand regelforekomst (559b). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Regelandring godkand: _kanda_forekomster

Specifikation: /Users/max/StartKlart/output/spec/563_svit_mejltransport_forekomst.md (2043 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main; borja med git status (ren). Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stang aldrig av TLS-verifiering. Hooken och .claude/ rors inte. I data/regler andras bara _sparrar/kanda_forekomster.json enligt AJN; docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AJM — svit.sh
AJN — kand forekomst
AJO — kontroll

Nyckelord:
AJM: SVIT MEJL_TRANSPORT=mock
AJN: kanda_forekomster.json
AJO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/563/rapport.md.
Rapportrad: AJM, AJN, AJO
Sist i rapporten: HEAD lokalt (main), origin/main (VPS ej kontrollerad), sedan raden SAMLAT.
