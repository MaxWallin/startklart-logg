Session 341 — Fältordning Trakt / Enhet / Block i steg 1, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/341_faltordning_enhet_block.md (2893 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP efter CP. Hela sviten körs INTE; berörda testfiler med lokal server, 0 failed och 0 skipped. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
CP — ändring
CQ — avslut

Nyckelord:
CP: BASLINJE
CQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/341/rapport.md.
Rapportrad: CP, CQ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
