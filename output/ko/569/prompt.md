Session 569 — Natt: kartlaggning kodsidan for nya kommuner 2380 2580 0163 0123 0186. Bara lasning. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/569_natt_kartlagg_nya_kommuner.md (3430 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-20, INGET committas eller pushas pa main, ingen merge. Sist: git checkout main (arbetskopian pa main, ren). Inga kodandringar, inga testandringar, inga nya testfiler. Ingen deploy, inga riktiga mejl, ingen server startas, inga kommandon mot servern, inget mot produktionen, inga natverksanrop mot kommuner eller Lantmateriet, mot Neon bara SELECT. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler, data/byggr och scripts/svit.sh rors inte. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
ANK — gren
ANL — kommunlistor och kommunkrav
ANM — kartdata och byggnadsdata
ANN — tester och fixtures
ANO — avslut

Nyckelord:
ANK: natt/2026-11-20
ANL: PILOTKOMMUNER
ANM: byggnad_
ANN: fixtures
ANO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/569/rapport.md.
Rapportrad: ANK, ANL, ANM, ANN, ANO
Sist i rapporten: HEAD natt/2026-11-20, origin/natt/2026-11-20, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
