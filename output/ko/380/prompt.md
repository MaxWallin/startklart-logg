Session 380 — Rättning av två testfiler som stoppade deploy 379 (gammalt beteende från 376/377), dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/380_testrattning_376_377.md (3009 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_frontend_sektioner.py, tests/test_innervagg_etikett_361.py

Beteckningar:
HR — rättning
HS — avslut

Nyckelord:
HR: RATTNING
HS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/380/rapport.md.
Rapportrad: HR, HS
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
