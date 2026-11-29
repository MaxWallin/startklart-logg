Session 576 — Natt: e2e_prod --befintlig-hojd manuellt + PID-las i svit.sh + kontroll grandid. Bara verktyg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/576_natt_e2e_hojd_svit_las.md (4182 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-21, INGET committas eller pushas pa main, ingen merge. Sist: git checkout main (arbetskopian pa main, ren). Bara scripts/e2e_prod.py och scripts/svit.sh andras. Inga testandringar, inga nya testfiler. Ingen deploy, inga riktiga mejl, ingen server startas, inga kommandon mot servern eller VPS, inget mot produktionen (e2e_prod.py bara --help), inga natverksanrop mot kommuner eller Lantmateriet, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, startklart/, static/, tests/, data/regler (inkl. _sparrar), docs/regler och data/byggr rors inte. HELA SVITEN KORS INTE (pytest tests/ forbjudet; svit.sh bara i vagran-provet i APA med lasfil pid 1). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AOY — gren
AOZ — e2e_prod befintlig-hojd
APA — PID-las i svit.sh
APB — kontroll grandid
APC — avslut

Nyckelord:
AOY: natt/2026-11-21
AOZ: --befintlig-hojd
APA: startklart_svit.pid
APB: grandid
APC: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/576/rapport.md.
Rapportrad: AOY, AOZ, APA, APB, APC
Sist i rapporten: HEAD natt/2026-11-21, origin/natt/2026-11-21, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
