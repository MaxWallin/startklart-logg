Session 656 — Ihopslagning natt/2026-11-27 (653 skordaren + 655 vakt-regex) pa main: fast-forward. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/656_ihopslagning_natt_2026-11-27.md (1726 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/655/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git push --force, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras for hand; bara fast-forward, push av main och radering av grenen natt/2026-11-27. Kor inte vakten eller bevakaren, inga launchctl-kommandon, starta eller stoppa inga processer. output/ko/ rors inte. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS, inget mot produktionen eller Neon. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BCG — kontroll
BCH — fast-forward, tester och stadning

Nyckelord:
BCG: ancestor
BCH: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/656/rapport.md.
Rapportrad: BCG, BCH
Sist i rapporten: HEAD main, origin/main, git branch -a | grep natt, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
