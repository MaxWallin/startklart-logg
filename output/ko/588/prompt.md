Session 588 — Sla ihop natt/2026-11-22 med main (ff). Bara git + tester. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/588_sla_ihop_natt_2026-11-22.md (1471 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga kodandringar, inga testandringar, inga nya testfiler. Bara ff-merge av natt/2026-11-22. Ingen deploy, inga riktiga mejl, uvicorn och server.sh startas inte, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AQH — forkontroll
AQI — sla ihop
AQJ — avslut

Nyckelord:
AQH: 7034fee
AQI: ff-only
AQJ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/588/rapport.md.
Rapportrad: AQH, AQI, AQJ
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
