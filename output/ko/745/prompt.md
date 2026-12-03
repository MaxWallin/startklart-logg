Session 745 - Fas B: profil + kundguide for 0114 Upplands Vasby + rattning av 0191-guiden (filnamn, ogrundad mening) ur inloggad kartlaggning 2026-12-01. Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/745_fasB_profil_0114.md (5016 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_745.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/745/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BMC - profilen
BMD - kundguiden
BME - tester, commit

Nyckelord:
BMC: etjanst_svar
BMD: kundguide
BME: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/745/rapport.md.
Rapportrad: BMC, BMD, BME
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
