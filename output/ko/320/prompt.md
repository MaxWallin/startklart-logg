Session 320 — Rättning efter 319: stavning i avståndsraden, lösryckt tecken, synligare områden A/B/C på mobil
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/320_rattning_319.md (3414 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Dagtid direkt på main. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara de berörda testfilerna i specen. Montörsflödet (KUNDFLODE=0) oförändrat. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AF — baslinje och rättning
AG — bevis
AH — avslut

Nyckelord:
AF: BASLINJE
AG: e2e_320
AH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/320/rapport.md.
Rapportrad: AF, AG, AH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
