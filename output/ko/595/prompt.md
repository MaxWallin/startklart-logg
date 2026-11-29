Session 595 — Kommunprofil Ostersund 2380 in i piloten. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/595_kommunprofil_ostersund.md (4586 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Starta egen server bara om ingen lyssnar, och stang den du startade. Stang aldrig av TLS-verifiering. Ingen inloggning i kommunernas e-tjanster, inga inskick. Hooken, .claude/, data/regler (inkl. _sparrar) och docs/regler rors inte. I startklart/data/byggr far BARA den nya filen 2380.json skapas. De atta gamla kommunernas krav andras inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_kommunprofil_2380_595.py, tests/fixtures/kommunprofil_baslinje_571.json (bara nycklar enligt specen), och i befintliga testfiler BARA hardkodade kommunlistor/dictar/parametrize med dagens atta koder eller namn samt forvantad pilottext (Max 2026-11-22, redovisa fil och varje rad). Ovriga andringar i tester forbjudna.

Beteckningar:
ARH — kartlaggning
ARI — profil och data
ARJ — tester
ARK — bilder och avslut

Nyckelord:
ARH: kartlaggning_2380
ARI: skorsten_kommuntext
ARJ: passed
ARK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/595/rapport.md.
Rapportrad: ARH, ARI, ARJ, ARK
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
