Session 608 — Sviten gron efter 594-603 (deploy 604 STOPP 13 failed). Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/608_svit_efter_594_603.md (2868 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, docs/regler, data/byggr och startklart/data/kommuner rors inte; i data/regler far BARA data/regler/_sparrar/_kanda_forekomster.json andras (spec ATI). Svit bara via bash scripts/svit.sh 608, EN gang. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_pilotkommuner_180.py, tests/test_guide_rivning_rattning_246.py, tests/test_etjanst.py, tests/test_entreprenor_bara_namn_591.py, tests/test_kommunprofil_571.py (bara om baslinjen inte racker)

Beteckningar:
ATI — klassa de 13
ATJ — ratta och prova
ATK — avslut

Nyckelord:
ATI: regression
ATJ: SVIT RESULTAT
ATK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/608/rapport.md.
Rapportrad: ATI, ATJ, ATK
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
