Session 734 - Ko-servern: orsak och rattning for test_fasad_forhandsvisning_463 (bild inom 5 s), lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/734_fasad_forhandsvisning_463_server.md (2530 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/733/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt. Ar main inte ren och lika med origin/main vid start: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen eller Neon, ingen webblasare mot produktionen. Installera inga paket globalt. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/734/. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BLA - orsak
BLB - rattning
BLC - commit

Nyckelord:
BLA: orsak
BLB: passed
BLC: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/734/rapport.md.
Rapportrad: BLA, BLB, BLC
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
