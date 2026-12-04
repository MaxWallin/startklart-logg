Session 769 — Ritmotor del b steg 2: fristaende generator sektion.py + mattlinje.py (ingen kundpaverkan). Pa main, commit + push. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/769_sektion_generator.md (2474 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main: STOPP.

Tillåtna teständringar: ny tests/test_sektion_generator_769.py. Inga befintliga tester andras.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara startklart/generators/sektion.py (ny), startklart/generators/mattlinje.py (ny), den nya testfilen och output/ far andras. fasadritning.py, routes, byggr, mejl och static andras INTE. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta i forgrunden pa sviten med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_769.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_769.log | tail -8' (timeout 1800000 ms). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det - inte heller genom att skriva om koden pa annat satt - STOPP. Commit och push utan fraga, avsluta utan fragor.

Steg BOS, BOT, BOU, BOV, BOW, BOX enligt specen, i ordning. Varje steg: rubrik '## Bxx', en rad 'Nyckelord: <ord>' (BOS: fasadritning, BOT: mattlinje, BOU: rita_sektion_eldstad, BOV: test_sektion_generator_769, BOW: sektion_lahall, BOX: SAMLAT), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/769/rapport.md.
