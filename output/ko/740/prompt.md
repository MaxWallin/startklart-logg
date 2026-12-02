Session 740 - Nattlig korning av iCloud-spegeln (scripts/backup_icloud.sh). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/740_icloud_natt.md (892 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR/AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash/reset/clean/push --force. Inget committas. scripts/backup_icloud.sh andras inte. Bara output/korningar/740/, output/backup_logg/ och mappen StartKlart-backup i iCloud Drive far andras. Kopiering av .env och lokal_hemligt/ ar godkand av Max, men innehallet LASES ALDRIG och visas aldrig (bara ls). Inga tester, ingen deploy, inga mejl, inget mot servern. Kor inte vakten eller bevakaren, inga launchctl-kommandon. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BLO — spegel

Nyckelord:
BLO: spegel

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/740/rapport.md.
Rapportrad: BLO
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
