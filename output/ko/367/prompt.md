Session 367 — Raden Yttervägg inom 1 m mäts som pilen (rättning efter 365/366), dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/367_rad_samma_matt_som_pil.md (4746 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_367/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_placering_zoner_319.py, tests/test_pilar_kant_363.py, tests/test_steg3_355.py, tests/test_innervagg_etikett_361.py, tests/test_planritning_pilar_355.py

Beteckningar:
FY — samma mätning
FZ — tester och bilder
GA — avslut

Nyckelord:
FY: SAMMA
FZ: BILDER
GA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/367/rapport.md.
Rapportrad: FY, FZ, GA
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
