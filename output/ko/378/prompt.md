Session 378 — Max 2026-11-03: samma inzoomning på dator som på iPhone i steg 3, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/378_zoom_pa_dator.md (3900 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_378/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_mobilzoom_331.py, tests/test_steg3_355.py, tests/test_steg3_dator_overlay_368.py

Beteckningar:
HJ — zoom på dator
HK — tester och bilder
HL — avslut

Nyckelord:
HJ: ZOOM
HK: BILDER
HL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/378/rapport.md.
Rapportrad: HJ, HK, HL
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
