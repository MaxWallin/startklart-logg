Session 354 — Justeringar del B: byggnadsval med rivningens karta i steg 1, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/354_byggnadsval_karta_steg1.md (6267 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_354/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_ordning_steg3_284.py, tests/test_byggval_272.py, tests/test_frontend_kontrakt.py, tests/test_frontend_sektioner.py, tests/test_steg1_353.py, tests/test_frontend_eldstad_behavior.py

Beteckningar:
EC — karta i steg 1
ED — liten rättning från 353
EE — tester, e2e och bilder
EF — avslut

Nyckelord:
EC: KARTA
ED: BADGE
EE: BILDER
EF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/354/rapport.md.
Rapportrad: EC, ED, EE, EF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
