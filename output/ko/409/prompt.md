Session 409 — Skalfel i fasadritningen rättas (1:100 i båda riktningar) + skalkontroll av alla ritningar, tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/409_skala_fasadritning.md (4652 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas; låser ett test den felaktiga skalan: STOPP efter LQ med lista. Hela sviten och scripts/svit.sh körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
LP — baslinje
LQ — mätning av alla ritningar (före)
LR — rättning
LS — tester
LT — bilder och avslut

Nyckelord:
LP: BASLINJE
LQ: skala
LR: 1:100
LS: overlapp
LT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/409/rapport.md.
Rapportrad: LP, LQ, LR, LS, LT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
