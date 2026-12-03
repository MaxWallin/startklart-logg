Session 747 - Fas B valbara: pilot=True for 7 kommuner + pilotkontroll med riktig generering. Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/747_fasB_pilot.md (2273 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_747.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/747/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BMI - pilot pa
BMJ - pilotkontroll
BMK - tester, commit

Nyckelord:
BMI: pilot
BMJ: PASS
BMK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/747/rapport.md.
Rapportrad: BMI, BMJ, BMK
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
