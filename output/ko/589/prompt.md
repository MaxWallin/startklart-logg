Session 589 — Fasadvarningen visar varfor (NVI 3000-fall, lutning, avstand till nock). Max ser. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/589_fasadvarning_varfor.md (3633 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon, inga natverksanrop mot kommuner eller Lantmateriet. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. krav() och skorsten_hojd() andras inte. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_fasadvarning_varfor_589.py

Beteckningar:
AQK — kartlagg
AQL — motivering i backend
AQM — visa i webben
AQN — avslut

Nyckelord:
AQK: taktackning
AQL: motivering
AQM: varfor_375.png
AQN: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/589/rapport.md.
Rapportrad: AQK, AQL, AQM, AQN
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
