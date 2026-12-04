Session 772 — Natt: sektionsritning runda 3 (nyckelplan + skorstenstext), fristaende, ingen kundpaverkan. Gren natt/2026-12-04, aldrig main. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/772_sektion_nyckelplan.md (3552 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main vid start (otrackad logs/server.pid ar ok): STOPP.

Tillåtna teständringar: ny tests/test_sektion_ritning_772.py. Inga befintliga tester andras.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Inget committas eller pushas pa main. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara startklart/generators/sektion.py, startklart/generators/mattlinje.py, den nya testfilen och output/korningar/772/ far andras. fasadritning.py, routes, byggr, mejl, static, rules och config andras INTE. output/ko/ rors inte - ko-filerna (PAGAR, KLAR, AVBRUTEN) skriver bara bevakaren. Svit: starta i bakgrunden med bash scripts/k.sh bash -c 'bash scripts/svit.sh 772 > /tmp/svit_772.log 2>&1 &' och vanta i forgrunden med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_772.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_772.log | tail -8' (timeout 1800000 ms). Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det - inte heller genom att skriva om koden pa annat satt - STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BPE - gren
BPF - rattningar
BPG - tester, svit, commit

Nyckelord:
BPE: natt/2026-12-04
BPF: nyckelplan
BPG: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/772/rapport.md.
Rapportrad: BPE, BPF, BPG
Sist i rapporten: HEAD main, origin/main, origin/natt/2026-12-04, git branch --show-current, git status. VPS och startklart-ko ej kontrollerade.
