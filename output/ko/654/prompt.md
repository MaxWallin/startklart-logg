Session 654 — Natt: utredning AVBRUTEN-felet i kon (las-bara, forslag som patchfil). Ingen commit, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/654_natt_utredning_avbruten.md (1512 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/653/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git checkout. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inget committas eller pushas. Endast output/utredning_654/ och output/korningar/654/ far skrivas; scripts/, .claude/, config/, startklart/, static/, tests/ och output/ko/ rors inte (bara lases). Kor inte bevakaren, starta eller stoppa inga launchd-jobb. Ingen deploy, inga mejl, inget natverk, inga kommandon mot servern eller VPS. Inga tester kors. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig hemligheter ur .env. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BCC — fakta
BCD — orsak och forslag

Nyckelord:
BCC: villkor
BCD: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/654/rapport.md.
Rapportrad: BCC, BCD
Sist i rapporten: HEAD main, origin/main, git branch --show-current, git status, sedan raden SAMLAT. VPS ej kontrollerad.
