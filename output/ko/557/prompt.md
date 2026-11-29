Session 557 — Natt: example.com i mejl_demo_541 + kartlaggning instabila Playwright. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/557_natt_demoadress_playwright.md (3086 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-18, INGET committas eller pushas pa main, ingen merge. Ingen deploy, inga riktiga mejl (lokal server alltid MEJL_TRANSPORT=mock, visa med ps -E), mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. Inga tester andras. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa natt/2026-11-18, avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AII — gren
AIJ — testadress i demoskriptet
AIK — kartlaggning Playwright
AIL — avslut

Nyckelord:
AII: natt/2026-11-18
AIJ: mejl_demo_541
AIK: resultat.md
AIL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/557/rapport.md.
Rapportrad: AII, AIJ, AIK, AIL
Sist i rapporten: HEAD lokalt (natt/2026-11-18), origin/natt/2026-11-18 och origin/main (VPS ej kontrollerad).
