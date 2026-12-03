Session 748 - Slutfor 747 (Fas B som pilotkommuner, ostagat) + rattningar efter riktig pilotkontroll (HTTP 500 max_mb, bilagor.format) och regelgranskning 747. Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/748_fasB_rattning_granskning.md (5714 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar HEAD inte lika med origin/main (6b87438) vid start: STOPP. Ostagade andringar ska vara exakt 747:s 9 filer (se specen) + otrackad logs/server.pid; annat: STOPP. Aldrig git checkout/restore av dessa filer.

Tillåtna teständringar: tests/test_kommunprofil_571.py, tests/test_rivning_pilot_223.py, tests/test_pilotkommuner_180.py, tests/test_etjanst.py, tests/test_pilotklart_fasB_746.py, tests/test_kundguide_fasB_742.py, tests/test_kundguide_fasB_743.py, tests/test_kundguide_fasB_744.py, tests/test_kundguide_fasB_745.py, tests/test_kommunnamn_241.py, tests/test_grundprofil_620.py, tests/test_skillnadsprofiler_635.py, tests/test_bilagor*.py, tests/fixtures/kommunprofil_baslinje_571.json, nya tests/test_kundguide_fasB_748.py. Bara forvantningar som foljer av specens andringar; inga tester tas bort eller hoppas over; varje andring med diff i rapporten.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_748.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/748/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BML - profilerna
BMM - kundguiden
BMN - tester, commit

Nyckelord:
BML: etjanst_svar
BMM: kundguide
BMN: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/748/rapport.md.
Rapportrad: BML, BMM, BMN
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
