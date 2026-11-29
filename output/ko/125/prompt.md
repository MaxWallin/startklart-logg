Session 125 — Skydd mot stora loggar, server.sh, kön stoppar skenande körningar, pilotfallet befintlig skorsten. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/125_loggskydd_server_pilotkorning.md (8213 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern startas bara med scripts/server.sh, aldrig i bakgrunden. Högst 60 rader per Write eller Edit. Ingen produktkod (startklart/, static/). Ingen deploy, inga riktiga mejl, inga produktionskommandon. Inga mockade svar i det som bevisar S6. Varje fallet kommando redovisas med tid i rapporten. OK bara när det prövades. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
S1 — baslinje
S2 — scripts/server.sh
S3 — spärrar mot stora loggar
S4 — kön stoppar skenande och döda körningar
S5 — avslut av 124
S6 — pilotfallet befintlig skorsten
S7 — hela sviten och dokumenten
S8 — commits, granskning, spegling, städning

Nyckelord:
S1: BASLINJE
S2: SERVER
S3: avkortad
S4: AVBRUTEN
S5: KORMAPPAR
S6: befintlig
S7: passed
S8: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md. Skriv rapporten även till output/korningar/125/rapport.md.
Rapportrad: S1, S2, S3, S4, S5, S6, S7, S8
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
