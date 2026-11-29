Session 548 — Matpunkt = verklig bredd (546b) + kundmejlets amne med fastighet. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/548_matpunkt_amne.md (3351 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen deploy, inga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. Befintliga tester andras inte utom de namngivna nedan. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_fasad_nvi3000_408.py, tests/test_skorstenshojd_544.py, tests/test_not_under_nock_496.py, tests/test_matpunkt_546.py, tests/test_amne_548.py

Beteckningar:
AHB — matpunkt
AHC — amne med fastighet
AHD — avslut

Nyckelord:
AHB: verklig bredd
AHC: fastighet
AHD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/548/rapport.md.
Rapportrad: AHB, AHC, AHD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
