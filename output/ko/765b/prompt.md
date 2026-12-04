Session 765b — Ratta testforsvagningen fran 763: 0127/0138 i pilotkontrollens MATRIS som ej pilot, test 746 aterstallt. Pa main, commit + push. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/765b_matris_fasC.md (1411 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main: STOPP.

Tillåtna teständringar: tests/test_pilotklart_fasB_746.py, bara aterstallning av test_matris_tacker_alla_profil_kommuner till versionen i 88ba5cb.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara scripts/pilotklart.py (MATRIS) och testfilen ovan far andras. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta i forgrunden pa sviten med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_765b.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_765b.log | tail -8' (timeout 1800000 ms). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det - inte heller genom att skriva om koden pa annat satt - STOPP. Commit och push utan fraga, avsluta utan fragor.

Steg BOC, BOD, BOE, BOF enligt specen, i ordning. Varje steg: rubrik '## Bxx', en rad 'Nyckelord: <ord>' (BOC: MATRIS, BOD: aterstallt, BOE: passed, BOF: SAMLAT), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/765b/rapport.md.
