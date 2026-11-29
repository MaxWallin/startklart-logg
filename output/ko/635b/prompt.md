Session 635b - Skillnadsprofiler: falt-arrayer som avvikelser per id. Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/635b_skillnadsprofiler_falt.md (2057 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main; borja med git status - smutsig arbetskopia: STOPP. HEAD main ska vara 1e23d79, annars redovisa och fortsatt bara om skillnaden ar docs. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Lokal server bara via bash scripts/server.sh. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler och docs/regler rors inte. I startklart/data/kommuner far de 11 kommunfilerna skrivas om (inte _grund.json); startklart/kommuner/profil.py far andras enligt specen. data/byggr, static/ och requirements.txt rors inte. Nya/flyttade filer: tests/fixtures/skillnadsprofiler_fore_635.json. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_skillnadsprofiler_635.py (bara sokvagen till fixturen), ny fil tests/fixtures/skillnadsprofiler_fore_635.json

Beteckningar:
AZE — falt-merge
AZF — prova
AZG — avslut

Nyckelord:
AZE: id
AZF: passed
AZG: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/635b/rapport.md.
Rapportrad: AZE, AZF, AZG
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
