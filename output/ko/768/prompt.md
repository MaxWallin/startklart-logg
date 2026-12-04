Session 768 — Gron svit pa main (MATRIS 0127/0138 fullstandiga) och commit av 767:s filer. Pa main, commit + push. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/768_matris_svit_767commit.md (1920 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt. Ar main inte lika med origin/main: STOPP.

Tillåtna teständringar: tests/test_pilotklart.py, bara forvantat set i test_matris_har_alla_fem_kommuner (+ '0127', '0138'); redovisa med diff. Nya/otrackade tests/test_sektion_regel_767.py committas oforandrad.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara scripts/pilotklart.py, tests/test_pilotklart.py och de tva 767-filerna far andras/committas. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta i forgrunden pa sviten med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_768.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_768.log | tail -8' (timeout 1800000 ms). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det - inte heller genom att skriva om koden pa annat satt - STOPP. Commit och push utan fraga, avsluta utan fragor.

Steg BOO, BOP, BOQ, BOR enligt specen, i ordning. Varje steg: rubrik '## Bxx', en rad 'Nyckelord: <ord>' (BOO: MATRIS, BOP: fullstandiga, BOQ: passed, BOR: SAMLAT), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/768/rapport.md.
