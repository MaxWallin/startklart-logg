Session 541 — Kundflodet: 'Skicka handlingarna till kunden' i sista steget, zip kvar (Max prio 1). Ingen deploy, inga riktiga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/541_mejl_kund.md (5092 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen deploy, inga mejl (bara mockad transport), inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. Befintliga tester andras inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa main, avsluta utan fragor.

Tillatna testandringar: tests/test_mejl_kund_541.py, tests/test_mejl_kund_541_playwright.py

Beteckningar:
AFP — kartlaggning
AFQ — bygg
AFR — dokument
AFS — avslut

Nyckelord:
AFP: KUNDFLODE
AFQ: Skicka handlingarna till kunden
AFR: STATUS
AFS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/541/rapport.md.
Rapportrad: AFP, AFQ, AFR, AFS
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
