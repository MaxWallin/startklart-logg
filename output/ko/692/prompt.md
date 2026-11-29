Session 692 - Push av 28aafad till origin/main (nytt forsok). Ingen kodandring, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/692_push_28aafad.md (836 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/691/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras, inga commits, bara git push origin main EN gang. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Inga tester, ingen svit. Ingen deploy, inga mejl, inget mot servern eller produktionen. Las aldrig inloggningsuppgifter eller .env, kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BGR - push

Nyckelord:
BGR: PUSH

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/692/rapport.md.
Rapportrad: BGR
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
