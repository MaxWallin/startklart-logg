Session 760 — Exempelpaket Lahall 12:9 med eldstaden flyttad (mitt emellan nock och yttervagg), Max 2026-12-03. Inga kodandringar, inga commits, inget mot produktionen, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/760_eldstad_flytt_exempelpaket.md (1842 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras, ingen commit, ingen push. Bara las mot Lantmateriet (som generatorn gor). Aldrig git stash. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/exempelpaket_760/. Avsluta utan fragor.

Steg BNU, BNV, BNW, BNX enligt specen, i ordning. Varje steg: rubrik '## BNx', en rad 'Nyckelord: <ord>' (BNU: indata, BNV: regelmotor, BNW: exempelpaket_760, BNX: titelfalt), kommandon med utdata, 'Status: OK' bara nar det provats, annars STOPP.

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/760/rapport.md.
