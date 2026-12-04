Session 766 — Ritmotor del b: kartlaggning och designforslag for sektionsritning eldstad. Inga kodandringar, inga commits, inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/766_sektion_kartlaggning.md (2108 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen fil utanfor output/ andras. Aldrig git stash. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/766/. Avsluta utan fragor.

Steg BOG, BOH, BOI, BOJ enligt specen, i ordning. Varje steg: rubrik '## Bxx', en rad 'Nyckelord: <ord>' (BOG: generators, BOH: 766_design_sektion, BOI: sektion_skiss, BOJ: status), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/766/rapport.md.
