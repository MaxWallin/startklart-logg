Session 370 — Planritningens PDF: rumsnamn, klippt innervägg, pil-etiketter och bokstaven A, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/370_pdf_rester.md (4983 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_370/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_planritning_rum_316.py, tests/test_innervagg_etikett_361.py, tests/test_innervagg_server_356.py, tests/test_planritning_pilar_355.py, tests/test_pilar_kant_363.py, tests/test_pil_innervagg_369.py

Beteckningar:
GH — layout
GI — tester och bilder
GJ — avslut

Nyckelord:
GH: LAYOUT
GI: BILDER
GJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/370/rapport.md.
Rapportrad: GH, GI, GJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
