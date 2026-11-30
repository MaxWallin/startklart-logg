Session 705 - Daglig kopia av hela StartKlart till iCloud Drive (skript + forsta korning). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/705_backup_icloud.md (2259 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/704/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bash-anrop med push/rsync: timeout 600000 ms. I StartKlart far bara scripts/backup_icloud.sh skapas och committas (plus output/korningar/705/ och output/backup_logg/). Utanfor StartKlart far bara mappen StartKlart-backup i iCloud Drive skapas/andras. Kopiering av .env och lokal_hemligt/ ar godkand av Max, men innehallet LASES ALDRIG och visas aldrig (bara ls). Inga tester, ingen deploy, inga mejl, inget mot servern. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BHU - atkomst
BHV - spegel
BHW - commit

Nyckelord:
BHU: atkomst
BHV: spegel
BHW: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/705/rapport.md.
Rapportrad: BHU, BHV, BHW
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
