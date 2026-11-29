Session 339 — Uven 3 (block eller enhet) och inre linjen i utbyggnader (samma inre polygon i steg 3 som på servern), dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/339_uven3_och_inre_linje.md (5587 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern startklart.ai. Lantmäteriet bara läsning via projektets egna funktioner lokalt. Mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP. Hela sviten körs INTE; berörda testfiler med lokal server, 0 failed och 0 skipped. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
CH — utredning Uven 3
CI — inre linjen
CJ — avslut

Nyckelord:
CH: BASLINJE
CI: inner_coords
CJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/339/rapport.md.
Rapportrad: CH, CI, CJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
