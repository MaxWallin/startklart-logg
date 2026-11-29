Session 607 — Jotul-skorden rattas pa gren dag/606 (forsakran, sprak, hela katalogen). Inget mot Neon. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/607_jotul_rattning.md (3028 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren dag/606 (finns, checkout + pull), INGET committas eller pushas pa main, ingen merge. Sist: git checkout main (arbetskopian pa main, ren). Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen. MOT NEON INGENTING: ingen anslutning, ingen migration, inga SELECT/INSERT, scripts/migrate.py kors inte. Natverk bara GET mot Jotuls publika webbplatser och documents.jotulgroup.com (robots.txt, minst 1 s mellan anrop); headless Playwright bara for att lasa produktsidor. Inget mot kommuner eller Lantmateriet. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler (inkl. _sparrar), docs/regler, data/byggr och startklart/data/kommuner rors inte. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_jotul_produktblad_606.py

Beteckningar:
ATF — klassning och sprak
ATG — hela katalogen
ATH — avslut

Nyckelord:
ATF: forsakran
ATG: bortvalda
ATH: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/607/rapport.md.
Rapportrad: ATF, ATG, ATH
Sist i rapporten: HEAD dag/606, origin/dag/606, HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
