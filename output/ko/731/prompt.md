Session 731 - Ko-servern: orsak och rattning for 444/507/Playwright-timeout, lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/731_server_444_507_timeout.md (2830 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/730/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt. Ar main inte ren och lika med origin/main vid start: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen eller Neon, ingen webblasare mot produktionen. Installera inga paket globalt. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/731/. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BKS - orsak
BKT - rattning
BKU - commit

Nyckelord:
BKS: orsak
BKT: passed
BKU: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/731/rapport.md.
Rapportrad: BKS, BKT, BKU
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
