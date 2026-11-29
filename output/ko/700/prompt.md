Session 700 - Kartlaggning (las-bar): nattlig backup av output/ till privat repo startklart-logg. Inga commits, ingen push.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/700_kartlaggning_backup_logg.md (1977 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/699/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Inga andringar utom output/kartlaggning_700/ och output/korningar/700/. Inga commits, ingen push, ingen clone, ingen git checkout/stash/reset/clean. git ls-remote EN gang med timeout 600000 ms. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga tester. Ingen deploy, inga mejl, inget mot servern eller produktionen. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter, .env eller lokal_hemligt/, kor aldrig git credential, security, gh auth eller keychain-kommandon; skriv aldrig ut en hittad hemlighet (bara filnamn). Hanger ett natanrop: STOPP for den delen. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BHI - nulage
BHJ - forslag

Nyckelord:
BHI: nulage
BHJ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/700/rapport.md.
Rapportrad: BHI, BHJ
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
