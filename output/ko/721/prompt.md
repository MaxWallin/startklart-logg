Session 721 - Natt: gren natt/2026-12-01 + omkorning av 720c-felen fil for fil. Inga andringar, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/721_natt_omkorning_720c.md (2013 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). ALDRIG git stash, reset, clean eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod, data eller tester andras. Inga commits. Gren natt/2026-12-01 skapas fran origin/main och pushas; INGET pushas pa main; ingen merge. Sist: git checkout main (ren). Ingen deploy, inga mejl, inget mot servrar eller VPS, inga ssh-kommandon; Neon bara via testerna och svit.sh som vanligt. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter eller .env. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats och malet natts, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BJR - gren
BJS - omkorning fil for fil

Nyckelord:
BJR: natt/2026-12-01
BJS: SVIT RESULTAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/721/rapport.md.
Rapportrad: BJR, BJS
Sist i rapporten: HEAD natt/2026-12-01, origin/natt/2026-12-01, origin/main och git branch --show-current (ska vara main), git status. VPS ej kontrollerad.
