Session 677 — Jamfor parkerat_647_648/651/666 mot main och arkivera. Inga commits, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/677_parkerat_jamfor_arkivera.md (1878 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/676/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force, aldrig git apply eller checkout av filer. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen fil i repot (startklart/, static/, tests/, scripts/, data/, docs/) andras, inga commits, ingen push. Bara mv inom output/ (parkerat_* -> output/arkiv/parkerat_2026-11-28/) och skrivning i output/korningar/677/. Aldrig rm. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS, inget mot produktionen eller Neon. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig inloggningsuppgifter eller .env. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BEW — jamforelse
BEX — arkivering

Nyckelord:
BEW: jamforelse
BEX: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/677/rapport.md.
Rapportrad: BEW, BEX
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), ls output/parkerat_* och output/arkiv/parkerat_2026-11-28/, sedan raden SAMLAT. VPS ej kontrollerad.
