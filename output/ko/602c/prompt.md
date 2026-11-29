Session 602c — Planritning roteras till huvudaxeln vid strikt skala (Lulea 1:100). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/602c_planritning_rotera.md (2742 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbeta pa main. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Starta egen server bara om ingen lyssnar, och stang den du startade. Stang aldrig av TLS-verifiering. Ingen inloggning i kommunernas e-tjanster, inga inskick. Hooken, .claude/, data/regler (inkl. _sparrar) och docs/regler rors inte. I startklart/data/byggr rors inget. Inga profiler andras. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_planritning_rotera_602c.py. Ovriga andringar i tester forbjudna.

Beteckningar:
ASQ — kartlagg
ASR — ratta
ASS — tester och bilder
AST — avslut

Nyckelord:
ASQ: display_coords
ASR: norrpil
ASS: passed
AST: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/602c/rapport.md.
Rapportrad: ASQ, ASR, ASS, AST
Sist i rapporten: HEAD lokalt (main) och origin/main EFTER push (VPS ej kontrollerad), sedan raden SAMLAT.
