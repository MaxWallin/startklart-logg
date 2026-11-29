Session 651 — Skydd C2a: konstruktionshandling-beslutet till servern. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/651_skydd_c2a_konstruktionshandling.md (3447 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/650/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Bara startklart/rules/, startklart/routes/eldstad.py, startklart/routes/produkter.py, static/js/eldstad.js, static/index.html (cacheversion), tests/fixtures/konstruktionshandling_651.json och tests/test_konstruktionshandling_651.py far andras (plus output/korningar/651/). Hooken, .claude/, config/, data/regler, docs/regler, befintliga filer i tests/fixtures och requirements.txt rors inte (ny fil tests/fixtures/konstruktionshandling_651.json far skapas). Befintliga testforvantningar andras ALDRIG. Sviten EXAKT EN GANG med bash scripts/svit.sh 651 (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_konstruktionshandling_651.py tests/fixtures/konstruktionshandling_651.json

Beteckningar:
BBV — facit
BBW — server och klient
BBX — tester
BBY — avslut

Nyckelord:
BBV: facit
BBW: konstruktionshandling
BBX: passed
BBY: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/651/rapport.md.
Rapportrad: BBV, BBW, BBX, BBY
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
