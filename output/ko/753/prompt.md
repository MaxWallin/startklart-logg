Session 753 - 0114 Upplands Vasby ej valbar (pilot false) fore Fas B-deploy, 17 pilotkommuner. Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/753_0114_ej_pilot.md (2137 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Tillåtna teständringar: tests/test_kommunprofil_571.py, tests/test_rivning_pilot_223.py, tests/test_pilotkommuner_180.py, tests/test_etjanst.py, tests/test_pilotklart_fasB_746.py, tests/test_kundguide_fasB_745.py, tests/test_kommunnamn_241.py, tests/fixtures/kommunprofil_baslinje_571.json (regenereras), samt annat test vars assert enbart foljer av att 0114 inte langre ar pilot (18 -> 17 namn/koder); redovisa varje med diff. Inga tester tas bort, hoppas over eller smalnas utover 0114.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_753.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/753/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BNB - 0114 av
BNC - pilotkontroll
BND - tester, commit

Nyckelord:
BNB: ej valbar
BNC: PASS
BND: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/753/rapport.md.
Rapportrad: BNB, BNC, BND
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
