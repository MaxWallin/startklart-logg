Session 761 — Ihopslagning av natt/2026-12-03 till main (cherry-pick 16993a4 pa 6294507). Ingen deploy, inget mot produktionen, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/761_ihopslagning_natt_2026-12-03.md (963 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen annan kod andras. Inga befintliga tester andras. Aldrig git stash. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta i forgrunden pa sviten med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_761.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_761.log | tail -8' (timeout 1800000 ms). Bash-anrop med git push: timeout 600000 ms. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Commit och push utan fraga, avsluta utan fragor.

Steg BNY, BNZ, BOA, BOB enligt specen, i ordning. Varje steg: rubrik '## Bxx', en rad 'Nyckelord: <ord>' (BNY: diff, BNZ: cherry-pick, BOA: passed, BOB: origin), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/761/rapport.md.
