Session 612 — Kontroll av vaderstreck pa fasadritningarna, LAHALL 12:9, eldstad SO / genomforing NV. Ingen kodandring. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/612_vaderstreck_lahall.md (2478 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. INGA andringar i startklart/, static/, tests/, scripts/, data/ eller config/. Lokal server bara via bash scripts/server.sh start/stop. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara Lantmateriet via appens egen klient. Stang aldrig av TLS-verifiering. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop ar tillatet). Las aldrig hemligheter ur .env. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Hjalpskript under output/korningar/612/. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AUD — geometri och koordinater
AUE — generera och kontrollera
AUF — avslut

Nyckelord:
AUD: azimut
AUE: FASAD MOT
AUF: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/612/rapport.md.
Rapportrad: AUD, AUE, AUF
Sist i rapporten: HEAD main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
