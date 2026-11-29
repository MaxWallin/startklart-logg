Session 393 — Natt (kvällskön): svit.sh startar lokal server före testinsamlingen och räknar errors. Gren natt/2026-11-04, aldrig main.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/393_natt_svit_server_errors.md (2703 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Arbeta på grenen natt/2026-11-04, push av grenen, aldrig main. Inga befintliga tester ändras, tas bort eller skippas. Ingen hel svit. Ingen deploy, inget mot produktionen eller servern, inga mejl, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
JJ — baslinje och gren
JK — svit.sh
JL — avslut

Nyckelord:
JJ: BASLINJE
JK: errors
JL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/393/rapport.md.
Rapportrad: JJ, JK, JL
Sist i rapporten: HEAD lokalt, origin/natt/2026-11-04 och origin/main (VPS ej kontrollerad).
