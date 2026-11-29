Session 358 — Fyra tester följer nya steg 1 (karta och Nästa), bara tester, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/358_tester_steg1_karta.md (3219 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras, bara de två tillåtna testfilerna och STATUS.md. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_nummerfalt_347.py, tests/test_frontend_klick.py

Beteckningar:
EU — sök efter fler
EV — rättning
EW — avslut

Nyckelord:
EU: SOK
EV: RATTAT
EW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/358/rapport.md.
Rapportrad: EU, EV, EW
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
