Session 696 - 7 testfastigheter in i config/testfastigheter.csv. Lokal commit pa main, ingen push, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/696_testfastigheter_7.md (1460 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/695/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. INGEN git push. Lokal commit pa main utan fraga. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara config/testfastigheter.csv far andras (plus output/korningar/696/). Inga testandringar. Ingen svit, ingen deploy, inga mejl, inget mot servern eller produktionen. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter eller .env. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BGZ - CSV

Nyckelord:
BGZ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/696/rapport.md.
Rapportrad: BGZ
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
