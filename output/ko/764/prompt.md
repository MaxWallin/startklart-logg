Session 764 — Taktackningsmaterial pa gavelfasaden (formfalt + etikett) + regelpost kommunkrav_0114_eldstad. Pa main, commit + push. Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Regeländring godkänd: kommunkrav_0114_eldstad
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/764_taktackning_gavel.md (3676 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Tillåtna teständringar: nya testfiler for 755; befintliga tester vars assert enbart foljer av cacheversion 20261203a eller av det nya frivilliga faltet (t.ex. faltlistor, formular-snapshot); redovisa varje med diff. Tester for fasadritning UTAN taktackningsmaterial far inte andras.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_764.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/764/. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BNJ - regelpost + falt
BNK - ritning
BNL - tester, commit

Nyckelord:
BNJ: taktackning
BNK: gavel
BNL: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/764/rapport.md.
Rapportrad: BNJ, BNK, BNL
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
