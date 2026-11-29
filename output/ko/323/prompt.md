Session 323 — Ihopslagning av grenen natt/2026-10-29 (321, 322) med main efter UI-tester mot lokal server
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/323_ihopslagning_natt_29.md (3782 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara de berörda testfilerna i specen, med lokal server, 0 failed och 0 skipped. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. Bara fast-forward; ingen kod ändras utöver ihopslagningen.

Beteckningar:
AN — förkontroll och UI-tester på grenen
AO — ihopslagning
AP — avslut

Nyckelord:
AN: BASLINJE
AO: fast-forward
AP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/323/rapport.md.
Rapportrad: AN, AO, AP
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-29 och origin/main (VPS ej kontrollerad).
