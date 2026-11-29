Session 587 — Natt: svit.sh vagrar starta nar en lokal server med KUNDFLODE=1 lyssnar. Bara verktyg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/587_natt_svit_serverkontroll.md (3398 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-22, INGET committas eller pushas pa main, ingen merge. Sist: git checkout main (arbetskopian pa main, ren). Bara scripts/svit.sh andras. Inga testandringar, inga nya testfiler. Ingen deploy, inga riktiga mejl, uvicorn och server.sh startas inte (bara den tillfalliga http.server i AQF 4b, som stanger sig sjalv efter 25 s), inga kommandon mot servern eller VPS, inget mot produktionen, inga natverksanrop mot kommuner eller Lantmateriet, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, startklart/, static/, tests/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ forbjudet; svit.sh bara i vagran-provet i AQF). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AQE — gren
AQF — vagran i svit.sh
AQG — avslut

Nyckelord:
AQE: natt/2026-11-22
AQF: KUNDFLODE=1
AQG: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/587/rapport.md.
Rapportrad: AQE, AQF, AQG
Sist i rapporten: HEAD natt/2026-11-22, origin/natt/2026-11-22, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
