Session 711b - Deploy-godkant ssh-jobb (Max Godkanns i chatten 2026-11-30) mot NY server startklart-ko 37.27.46.167, INTE produktionen: etapp 1a grundinstallation, kod och miljo, ett testprov.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/711_ko_server_etapp1a.md (3773 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/710/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash pa Macen (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Bash-anrop med apt, pip, rsync eller playwright install: timeout 600000 ms. ssh bara mot 37.27.46.167 (root och ko). Produktionsservern (89.167.47.25) och Neon rors ALDRIG, ingen deploy, inga mejl. Kopiering av .env och lokal_hemligt/ ar godkand av Max, men innehallet LASES ALDRIG och visas aldrig (bara ls -la). Ingen kod andras, inga commits i StartKlart. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer pa Macen. Avsluta utan fragor.

Beteckningar:
BIH - forkontroll
BII - grundinstallation
BIJ - kod och miljo
BIK - testprov och avslut

Nyckelord:
BIH: os-release
BII: ufw
BIJ: venv
BIK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/711b/rapport.md.
Rapportrad: BIH, BII, BIJ, BIK
Sist i rapporten: HEAD main pa Macen, HEAD i /home/ko/StartKlart pa servern, git status pa Macen. VPS ej kontrollerad.
