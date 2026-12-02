Session 729c - Kundguiden med e-tjanstens exakta faltnamn (ratta 729b:s kompakta rendering). Kod pa main. Ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/729c_kundguide_exakta_faltnamn.md (3802 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/729b/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt. Ar main inte ren och lika med origin/main (1c779ba eller senare docs) vid start: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Ingen deploy, inga ssh/scp/rsync, inga mejl, inget mot produktionen eller Neon, ingen webblasare mot produktionen. Sviten med bash scripts/svit.sh 729c (vanta med sleep-slingan i specen, i forgrunden), aldrig seriell pytest tests/. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/729c/ (kopiera kor_lokalt.py fran 729b). Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BKP - kartlaggning
BKQ - rattning och test
BKR - commit

Nyckelord:
BKP: faltnamn
BKQ: passed
BKR: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/729c/rapport.md.
Rapportrad: BKP, BKQ, BKR
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS ej kontrollerad.
