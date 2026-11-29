Session 355 — Justeringar del C: steg 3 stopp vid innerlinjen, avståndspilar till två väggar, klick zoomar in, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/355_steg3_innerlinje_pilar_klickzoom.md (6444 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_355/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_inre_linje_ui_339.py, tests/test_mobilzoom_331.py, tests/test_placering_zoner_319.py, tests/test_placering_zoner_ui_319.py, tests/test_iphone_steg3_329.py, tests/test_steg3_nara_yttervagg.py

Beteckningar:
EG — punkt 6 och 10
EH — punkt 7
EI — tester och bilder
EJ — avslut

Nyckelord:
EG: INNERLINJE
EH: PILAR
EI: BILDER
EJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/355/rapport.md.
Rapportrad: EG, EH, EI, EJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
