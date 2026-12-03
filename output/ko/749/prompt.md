Session 749 - Fas B profiler + kundguide efter kartlaggningens komplettering 2026-12-02 (0184, 0183, 0139, 0187). Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/749_fasB_komplettering.md (3365 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte ren och lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Tillåtna teständringar: tests/test_kundguide_fasB_742.py, tests/test_kundguide_fasB_743.py, tests/test_kundguide_fasB_744.py, tests/test_kundguide_fasB_745.py, tests/test_kundguide_fasB_748.py, tests/test_pilotklart_fasB_746.py, tests/test_kommunprofil_571.py, tests/fixtures/kommunprofil_baslinje_571.json, nya tests/test_kundguide_fasB_749.py. Bara forvantningar som foljer av specens andringar; inga tester tas bort eller hoppas over; varje andring med diff i rapporten.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_749.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/749/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BMO - profilerna
BMP - kundguiden
BMQ - tester, commit

Nyckelord:
BMO: etjanst_svar
BMP: kundguide
BMQ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/749/rapport.md.
Rapportrad: BMO, BMP, BMQ
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
