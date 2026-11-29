Session 674 — Natt: arkivera output/parkerat_* som redan finns i main. Ingen commit. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/674_natt_stada_parkerat.md (1301 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/673/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen commit, ingen push, inget grenbyte, ingen merge; arbetskopian stannar pa main. Bara mappar under output/ far flyttas, bara med mv till output/arkiv/parkerat_2026-11-28/; aldrig rm. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon, inget natverk. Hooken, .claude/, config/, data/, docs/, scripts/, startklart/, static/, tests/ och requirements.txt rors inte. Inga testandringar. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats och malet natts, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig hemligheter ur .env. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BEQ — kontroll
BER — flytt och avslut

Nyckelord:
BEQ: kontroll
BER: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/674/rapport.md.
Rapportrad: BEQ, BER
Sist i rapporten: git status, git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
