Session 715 - Fyra tester utan hardkodad /Users/max-sokvag (for ko-servern). Ingen produktkod, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/715_testsokvagar_linux.md (1789 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/714/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna under Tillatna testandringar far andras, och bara sokvagsrader. HELA SVITEN KORS INTE. Ingen deploy, inga mejl, inget mot servrar eller Neon, inga ssh-kommandon. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BIT - andring
BIU - tester och commit

Nyckelord:
BIT: Users
BIU: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/715/rapport.md.
Rapportrad: BIT, BIU
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
