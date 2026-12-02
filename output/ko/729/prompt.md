Session 729 - Kundguiden en sida aven for 0186 och 2380 (e2e-indata), kod pa main. Ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/729_kundguide_en_sida_0186_2380.md (2548 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/728/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt. Ar main inte ren och lika med origin/main vid start: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Ingen deploy, inga ssh/scp/rsync, inga mejl, inget mot produktionen eller Neon, ingen webblasare mot produktionen. Sviten med bash scripts/svit.sh 729 (nohup & disown + sleep i forgrunden), aldrig seriell pytest tests/. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/729/. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BKH - orsak
BKI - rattning och test
BKJ - commit

Nyckelord:
BKH: sidantal
BKI: passed
BKJ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/729/rapport.md.
Rapportrad: BKH, BKI, BKJ
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS ej kontrollerad.
