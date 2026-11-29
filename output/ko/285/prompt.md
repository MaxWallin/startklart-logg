Session 285 — Pilotkod med enkla koder som Max lagger till sjalv: startklart.ai kraver pilotkod (startsidan syns, allt bakom korten kraver kod). Max beslut 2026-10-26. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Tillatna testandringar: tests/conftest.py

Specifikation: /Users/max/StartKlart/output/spec/285b_pilotkod.md (6835 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Adminfilen: /Users/max/StartKlart/output/spec/285b_pilotadmin.json (134 bytes). Filen 285_pilotkoder.json anvands INTE.

Regler i korthet: sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ren ASCII i JS/Python/HTML med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Befintliga tester andras bara i filen pa raden Tillatna testandringar och bara for PILOTSPARR=0, med Edit-verktyget (aldrig python/sed/redirect); inga tester tas bort eller skippas, och sparrar kringgas aldrig. Hemligheter och pilotkoder skrivs aldrig ut. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern och inga anrop mot produktionen, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden; avsluta aldrig turen medan nagot kor. Doda aldrig processer utanfor Playwrights egen Chromium. Commit aldrig en annan sessions andringar. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Fraga aldrig om deploy eller commit. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
VB — baslinje
VC — sparren, tabellen och adminkoden
VD — kodrutan pa startsidan
VE — adminsidan
VF — tester
VG — avslut

Nyckelord:
VB: BASLINJE
VC: pilotkod
VD: startsidan
VE: pilotkoder
VF: test_pilotkod_285
VG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/285/rapport.md.
Rapportrad: VB, VC, VD, VE, VF, VG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
