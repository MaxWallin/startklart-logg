Session 609 — Regelgaranti NVI 3000-text + rivningsguiden med officiellt kommunnamn. Gren main. Ingen deploy.
Regelandring godkand: 609-nvi3000-fasadtext (Max 2026-11-23, bara data/regler/_sparrar/kanda_forekomster.json)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/609_regel_rivning_namn.md (2152 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, docs/regler, data/byggr och startklart/data/kommuner rors inte; i data/regler far BARA data/regler/_sparrar/kanda_forekomster.json andras. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_rivning_sista_sidan_250.py, tests/test_guide_rivning_rattning_246.py

Beteckningar:
ATL — regelgarantin
ATM — rivningsguidens kommunnamn
ATN — avslut

Nyckelord:
ATL: kanda_forekomster
ATM: officiellt_namn
ATN: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/609/rapport.md.
Rapportrad: ATL, ATM, ATN
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
