Session 377 — Max 2026-11-03: bokstaven A bort i steg 3 och planritningens PDF, det markerade området, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/377_ingen_bokstav_a.md (4000 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_377/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_pdf_layout_370.py, tests/test_stavning_steg3_333.py, tests/test_innervagg_356.py, tests/test_placering_zoner_ui_319.py, tests/test_iphone_steg3_329.py, tests/test_rattning_320.py, tests/test_etiketter_overlapp_362.py, tests/test_steg3_dator_overlay_368.py, tests/test_mobilzoom_331.py, tests/test_innervagg_server_356.py

Beteckningar:
HG — skärm och PDF utan A
HH — tester och bilder
HI — avslut

Nyckelord:
HG: UTAN_A
HH: BILDER
HI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/377/rapport.md.
Rapportrad: HG, HH, HI
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
