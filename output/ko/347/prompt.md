Session 347 — Ett nummerfält (3:68 eller 9) i stället för Block och Enhet i steg 1, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/347_ett_nummerfalt.md (5031 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_block_enhet_heltal_185.py, tests/test_frontend_eldstad_behavior.py, tests/test_frontend_klick.py, tests/test_rivning_heltal_snurra_227.py, tests/test_faltordning_341.py

Beteckningar:
DG — ändring
DH — tester och bilder
DI — avslut

Nyckelord:
DG: NUMMERFALT
DH: BILDER
DI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/347/rapport.md.
Rapportrad: DG, DH, DI
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
