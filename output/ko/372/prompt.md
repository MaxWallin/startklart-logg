Session 372 — Rättning av 370: rumsnamn och pil-etiketter helt inom huset, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/372_rattning_370_rumsnamn_etiketter.md (4580 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_372/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_pdf_layout_370.py, tests/test_pil_innervagg_369.py

Beteckningar:
GP — layout
GQ — tester och bilder
GR — avslut

Nyckelord:
GP: LAYOUT
GQ: BILDER
GR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/372/rapport.md.
Rapportrad: GP, GQ, GR
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
