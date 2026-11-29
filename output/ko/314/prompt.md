Session 314 — Ihopslagning av grenen natt/2026-10-28 (312, 313) med main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/314_ihopslagning_natt_28.md (3038 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara de berörda testfilerna i specen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. Bara fast-forward; ingen kod ändras utöver ihopslagningen.

Beteckningar:
ZC — förkontroll
ZD — ihopslagning
ZE — avslut

Nyckelord:
ZC: BASLINJE
ZD: fast-forward
ZE: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/314/rapport.md.
Rapportrad: ZC, ZD, ZE
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
