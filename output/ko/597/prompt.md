Session 597 — Kontraktstestet: 591 bakatkompatibla montorfalt. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/597_kontraktstest_montorfalt.md (2111 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara tests/test_frontend_kontrakt.py andras (ARP 2). Ingen produktkod. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. HELA SVITEN KORS INTE (pytest tests/ och svit.sh forbjudet). Starta egen server bara om ingen lyssnar, stang den du startade. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_frontend_kontrakt.py (bara undantagslistan BAKATKOMPATIBLA och pastaendet att JS inte skickar falten, Max 2026-11-22 591-beslut)

Beteckningar:
ARP — ratta
ARQ — avslut

Nyckelord:
ARP: BAKATKOMPATIBLA
ARQ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/597/rapport.md.
Rapportrad: ARP, ARQ
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
