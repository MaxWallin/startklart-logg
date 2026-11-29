Session 615 — Kommunprofil Åre 2321 in i piloten (eldstad). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/615_kommunprofil_are.md (5128 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock), inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Starta egen server bara om ingen lyssnar, och stang den du startade (server.sh). Stang aldrig av TLS-verifiering. Ingen inloggning i kommunernas e-tjanster, inga inskick. Hooken, .claude/, data/regler (inkl. _sparrar) och docs/regler rors inte. I startklart/data/byggr far BARA nya filen 2321.json skapas. De tio gamla kommunernas krav andras inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_kommunprofil_2321_615.py, tests/fixtures/kommunprofil_baslinje_571.json (bara 2321 + pilotlista/pilottext), och i befintliga testfiler BARA hardkodade kommunlistor/dictar/parametrize med dagens tio koder eller namn samt forvantad pilottext (Max 2026-11-23 'Läs in Åre', redovisa fil och varje rad). Ovriga andringar i tester forbjudna.

Beteckningar:
AUP — fore
AUQ — profil och data
AUR — tester
AUS — bilder och avslut

Nyckelord:
AUP: MÖRVIKEN
AUQ: 2321.json
AUR: passed
AUS: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/615/rapport.md.
Rapportrad: AUP, AUQ, AUR, AUS
Sist i rapporten: HEAD main och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
