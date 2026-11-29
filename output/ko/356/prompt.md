Session 356 — Justeringar del D: ett område runt eldstaden och en fråga om innervägg med håll, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/356_ett_omrade_innervagg.md (7885 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den (undantag: punkt EL 4b hoppas över). Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_356/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_placering_zoner_ui_319.py, tests/test_placering_zoner_319.py, tests/test_iphone_steg3_329.py, tests/test_mobilzoom_331.py, tests/test_rattning_320.py, tests/test_ingen_fraga_vid_yttervagg_332.py, tests/test_ingen_fraga_vid_yttervagg_ui_332.py, tests/test_stavning_steg3_333.py, tests/test_dolj_vaggruta_324.py, tests/test_frontend_kontrakt.py, tests/test_steg3_nara_yttervagg.py, tests/test_steg3_355.py, tests/test_planritning_pilar_355.py, tests/test_stavning_322.py

Beteckningar:
EK — området och frågan i steg 3
EL — formulär, server och planritning
EM — tester
EN — bilder
EO — avslut

Nyckelord:
EK: OMRADE
EL: FORMULAR
EM: TESTER
EN: BILDER
EO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/356/rapport.md.
Rapportrad: EK, EL, EM, EN, EO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
