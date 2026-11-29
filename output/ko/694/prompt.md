Session 694 - Forberedelse inloggad kartlaggning: inventering 11, testfastigheter 7 nya, SCB-rangordning. Inga commits.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/694_forberedelse_inloggad.md (2029 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/693/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Inga andringar i repot utom output/kartlaggning_694/ och output/korningar/694/, inga commits, ingen push, ingen git checkout/stash/reset/clean (lokal main ligger 1 commit fore origin - ror inte git). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen svit. Pilotkontrollen bara lokalt med TestClient och MEJL_TRANSPORT=mock. Ingen deploy, inga mejl, inget mot servern, produktionen eller Neon-skrivningar. Natanrop bara mot Lantmateriet (via produktens modul, hogst 40) och api.scb.se. Inga personuppgifter (agare) hamtas eller skrivs. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter eller .env (inte heller variabelnamn ur .env). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Ren ASCII-Python, enkla citattecken. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BGU - inventering
BGV - testfastigheter
BGW - rangordning

Nyckelord:
BGU: inventering
BGV: testfastigheter
BGW: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/694/rapport.md.
Rapportrad: BGU, BGV, BGW
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
