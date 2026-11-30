Session 704 - Push av forsta backupen till privat repo startklart-logg (storre postBuffer) + backupskripten i StartKlart. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/704_push_backup.md (1247 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/703/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bash-anrop med push: timeout 600000 ms. Ingen kod andras; i StartKlart bara commit av scripts/backup_logg.sh och scripts/backup_logg_sakerhet.py. I /Users/max/startklart-logg bara config http.postBuffer och push. Ingen global git config. Inga tester, ingen deploy, inga mejl, inget mot servern eller produktionen. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter eller .env; kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BHS - push loggrepo
BHT - skripten

Nyckelord:
BHS: PUSH
BHT: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/704/rapport.md.
Rapportrad: BHS, BHT
Sist i rapporten: HEAD main, origin/main, git status, samt HEAD och origin i /Users/max/startklart-logg. VPS ej kontrollerad.
