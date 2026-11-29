Session 362 — Följd på 361: planritningar granskade genom routen och etiketter som krockar på iPhone, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/362_rattning_361_route_etiketter.md (4499 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Befintliga tester ändras inte (se specen). Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_362/. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
FI — planritning genom routen
FJ — etiketter på iPhone
FK — avslut

Nyckelord:
FI: ROUTE
FJ: ETIKETTER
FK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/362/rapport.md.
Rapportrad: FI, FJ, FK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
