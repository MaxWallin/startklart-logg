Session 361 — Rättningar efter produktionskontrollen: innerväggsetiketter i steg 3 och överlapp i planritningen, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/361_rattning_innervagg_etiketter.md (4559 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Befintliga tester ändras inte (se specen). Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_361/. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
FF — rättningar
FG — tester och bilder
FH — avslut

Nyckelord:
FF: RATTAT
FG: BILDER
FH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/361/rapport.md.
Rapportrad: FF, FG, FH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
