Session 353 — Justeringar del A: komma blir kolon, fastighetstyp och våningar till steg 1, Norrtälje utan rökrör, utanpåliggande Kommer snart, Zooma ut, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/353_snabbfixar_steg1_0188_kommer_snart.md (6399 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_353/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_nummerfalt_347.py, tests/test_frontend_sektioner.py, tests/test_frontend_eldstad_behavior.py, tests/test_planritning_rum_ui_316.py, tests/test_mobilzoom_331.py, tests/test_frontend_kontrakt.py, tests/test_ordning_steg3_284.py

Beteckningar:
DX — punkt 2 och 9
DY — punkt 3 och 5
DZ — punkt 4
EA — tester och bilder
EB — avslut

Nyckelord:
DX: KOLON
DY: FLYTT
DZ: NORRTALJE
EA: BILDER
EB: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/353/rapport.md.
Rapportrad: DX, DY, DZ, EA, EB
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
