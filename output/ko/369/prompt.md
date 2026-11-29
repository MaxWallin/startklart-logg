Session 369 — Avståndspilen går till vald innervägg (Max 2026-11-03), dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/369_pil_till_innervagg.md (4836 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_369/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_pilar_kant_363.py, tests/test_innervagg_etikett_361.py, tests/test_steg3_355.py, tests/test_planritning_pilar_355.py, tests/test_rad_som_pil_367.py

Beteckningar:
GE — pil till innervägg
GF — tester och bilder
GG — avslut

Nyckelord:
GE: INNERVAGG
GF: BILDER
GG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/369/rapport.md.
Rapportrad: GE, GF, GG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
