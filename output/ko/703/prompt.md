Session 703 - Forsta backup forsok 2 (exkludera natloggar) till privat repo startklart-logg + backupskript i StartKlart. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/703_forsta_backup_forsok2.md (1901 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/702/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bash-anrop med clone/push: timeout 600000 ms. I StartKlart far bara scripts/backup_logg.sh och scripts/backup_logg_sakerhet.py andras (plus output/korningar/703/); commit och push pa main utan fraga. Utanfor StartKlart far bara /Users/max/startklart-logg skapas/andras. Inga tester utover att kora skripten, ingen svit. Ingen deploy, inga mejl, inget mot servern eller produktionen. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter, .env eller lokal_hemligt/; kor aldrig git credential, security, gh auth eller keychain-kommandon; skriv aldrig ut en hemlighet. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BHP - filter
BHQ - sakerhet
BHR - commit och push

Nyckelord:
BHP: filter
BHQ: sakerhet
BHR: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/703/rapport.md.
Rapportrad: BHP, BHQ, BHR
Sist i rapporten: HEAD main, origin/main, git status, samt HEAD i /Users/max/startklart-logg. VPS ej kontrollerad.
