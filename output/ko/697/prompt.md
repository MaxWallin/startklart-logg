Session 697 - BACKUP-forberedelse: inventering + textpaket i output/backup_697/. Inga commits, ingen push.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/697_backup_forberedelse.md (2347 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/696/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Inga andringar i repot utom output/backup_697/ och output/korningar/697/. Inga commits, ingen push, ingen git checkout/stash/reset/clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga tester, ingen server. Ingen deploy, inga mejl, inget mot servern eller produktionen. Kor inte vakten eller bevakaren, inga launchctl-kommandon (ls av LaunchAgents ar ok). output/ko/ rors inte. Las ALDRIG innehall i .env, lokal_hemligt/, *.key, *.pem, nyckelringen eller git credentials; bara sokvag och storlek. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BHA - inventering
BHB - textpaket

Nyckelord:
BHA: inventering
BHB: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/697/rapport.md.
Rapportrad: BHA, BHB
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
