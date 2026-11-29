Session 647 — Steg 1: Vald byggnad bara byggnadstyp + BYA, kortare BYA-text. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/647_vald_byggnad_bya.md (2552 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/646/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Bara static/index.html, static/js/ och tests/test_vald_byggnad_647.py far andras (plus output/korningar/647/). Hooken, .claude/, config/, data/regler, docs/regler, tests/fixtures och requirements.txt rors inte. Befintliga testforvantningar andras ALDRIG. Sviten EXAKT EN GANG med bash scripts/svit.sh 647 (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_vald_byggnad_647.py

Beteckningar:
BBK — andring
BBL — tester
BBM — avslut

Nyckelord:
BBK: byggnadsarea
BBL: passed
BBM: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/647/rapport.md.
Rapportrad: BBK, BBL, BBM
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
