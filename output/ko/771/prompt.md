Session 771 — Sektionsritning: rattningar runda 2 (fristaende, ingen kundpaverkan). Pa main, commit + push. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/771_sektion_rattningar2.md (2007 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main: STOPP.

Tillåtna teständringar: ny tests/test_sektion_ritning_771.py. Inga befintliga tester andras.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara startklart/generators/sektion.py, startklart/generators/mattlinje.py, den nya testfilen och output/ far andras. fasadritning.py, routes, byggr, mejl och static andras INTE. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta i forgrunden pa sviten med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_771.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_771.log | tail -8' (timeout 1800000 ms). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det - inte heller genom att skriva om koden pa annat satt - STOPP. Commit och push utan fraga, avsluta utan fragor.

Steg BPB, BPC, BPD enligt specen, i ordning. Varje steg: rubrik '## Bxx', en rad 'Nyckelord: <ord>' (BPB: sektion_lahall, BPC: test_sektion_ritning_771, BPD: SAMLAT), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/771/rapport.md.
