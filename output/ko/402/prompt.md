Session 402 — Ihopslagning av grenen natt/2026-11-04 (400, svit.sh) med main efter berörda tester
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/402_ihopslagning_natt_1104.md (4299 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE och scripts/svit.sh körs INTE; bara de berörda testfilerna i specen, 0 failed och 0 skipped. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. Ingen kod ändras utöver ihopslagningen; konflikter löses bara i de filer KQ nämner.

Beteckningar:
KP — förkontroll och tester på grenen
KQ — ihopslagning
KR — avslut

Nyckelord:
KP: BASLINJE
KQ: ihopslagning
KR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/402/rapport.md.
Rapportrad: KP, KQ, KR
Sist i rapporten: HEAD lokalt, origin/natt/2026-11-04 och origin/main (VPS ej kontrollerad).
