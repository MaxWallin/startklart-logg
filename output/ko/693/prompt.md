Session 693 - Kartlaggning (las-bar): alla 290 kommuner i formularet med niva 1/0. Ingen kodandring, ingen commit.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/693_kartlaggning_290_formular.md (2086 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/692/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Las-bar session: inga andringar i repot utom output/kartlaggning_693/ och output/korningar/693/, inga commits, ingen push, ingen git checkout/stash/reset/clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga tester, ingen svit, ingen server. Ingen deploy, inga mejl, inget mot servern, produktionen eller Neon. Ingen WebSearch/WebFetch. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter eller .env (inte heller variabelnamn ur .env). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BGS - nulage
BGT - forslag

Nyckelord:
BGS: nulage
BGT: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/693/rapport.md.
Rapportrad: BGS, BGT
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
