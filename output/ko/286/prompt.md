Session 286 — Rattning efter 285: startsidan med korten syns utan kod (kodrutan overst), Kod-kolumn pa /pilotkoder. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/286_pilotkod_rattning.md (3245 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Las aven /Users/max/StartKlart/output/spec/285b_pilotkod.md.

Regler i korthet: sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ren ASCII i JS/Python/HTML med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas, och sparrar kringgas aldrig (inga testskrivningar via python/sed). Hemligheter och pilotkoder skrivs aldrig ut. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern och inga anrop mot produktionen, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden; avsluta aldrig turen medan nagot kor. Doda aldrig processer utanfor Playwrights egen Chromium. Commit aldrig en annan sessions andringar. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Fraga aldrig om deploy eller commit. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
VH — baslinje
VI — startsidan med kort och kodruta
VJ — adminsidan
VK — tester och avslut

Nyckelord:
VH: BASLINJE
VI: korten
VJ: pilotkoder
VK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/286/rapport.md.
Rapportrad: VH, VI, VJ, VK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
