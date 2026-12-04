Session 763 — Fas C profiler + kundguide 0127 Botkyrka och 0138 Tyreso (pilot false, ej valbara). Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/763_fasC_profiler_0127_0138.md (3829 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Tillåtna teständringar: ny tests/test_kundguide_fasC_757.py; befintliga tester vars assert enbart foljer av att tva nya profilfiler (pilot false) finns, t.ex. profil-listor och tests/fixtures/kommunprofil_baslinje_571.json (regenereras); redovisa varje med diff. Pilotlistor (17 kommuner) far INTE andras.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_763.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/763/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BNQ - profilerna
BNR - kundguiden
BNS - tester, commit

Nyckelord:
BNQ: etjanst_svar
BNR: kundguide
BNS: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/763/rapport.md.
Rapportrad: BNQ, BNR, BNS
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
