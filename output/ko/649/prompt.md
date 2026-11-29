Session 649 — Kartlaggning Skydd C2: regellogik i webblasaren och plan. Las-bara, ingen kodandring, ingen commit, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/649_kartlaggning_skydd_c2.md (2388 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/648/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. INGEN kod andras, inget committas eller pushas, ingen gren. git status ren fore och efter. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS, inget mot produktionen eller Neon. Bara output/kartlaggning_649/ far skrivas. HELA SVITEN KORS INTE. Pilotkoder, IP och hemligheter skrivs aldrig ut. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BBQ — inventering
BBR — plan
BBS — avslut

Nyckelord:
BBQ: regellogik
BBR: plan
BBS: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/649/rapport.md.
Rapportrad: BBQ, BBR, BBS
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
