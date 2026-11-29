Session 319 — Steg 3: dra eldstaden, vrid, väggområden A/B/C och avstånd till vägg på planritningen
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/319_placering_vaggzoner.md (7344 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP. Referens: output/spec/318_prototyp_placering.html.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Dagtid direkt på main. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas; behövs det: STOPP efter AA. Hela sviten körs INTE; bara de berörda testfilerna i specen. Montörsflödet (KUNDFLODE=0) oförändrat. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AA — baslinje och kartläggning
AB — backend
AC — frontend
AD — bevis
AE — avslut

Nyckelord:
AA: BASLINJE
AB: stralavstand
AC: omrade
AD: e2e_319
AE: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/319/rapport.md.
Rapportrad: AA, AB, AC, AD, AE
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
