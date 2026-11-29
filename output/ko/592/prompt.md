Session 592 — Lidingo produktinformation steg 1: doktyp produktblad (migrationsfil) + skordare till lokal manifest. Inget till databasen. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/592_produktblad_doktyp_skord.md (3486 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen. MOT NEON INGENTING: ingen anslutning, ingen migration, inga SELECT/INSERT, scripts/migrate.py kors inte. Natverk bara GET mot tillverkarnas publika webbplatser (robots.txt, minst 1 s mellan anrop), inget mot kommuner eller Lantmateriet. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler (inkl. _sparrar), docs/regler, data/byggr och data/kommuner rors inte. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_migration_produktblad_592.py, tests/test_skorda_produktinfo_592.py

Beteckningar:
AQW — migrationsfil
AQX — skordare
AQY — avslut

Nyckelord:
AQW: produktblad
AQX: manifest.json
AQY: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/592/rapport.md.
Rapportrad: AQW, AQX, AQY
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
