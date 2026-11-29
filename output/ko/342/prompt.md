Session 342 — Sviten gav 200 skipped i 340: utredning och svit.sh med lokal server och stopp, dagtid pa main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/342_svit_skipped_utredning.md (3875 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP. Hela sviten körs INTE; bara de filer specen nämner. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
CR — utredning
CS — rättning av svit.sh
CT — avslut

Nyckelord:
CR: UTREDNING
CS: SVIT
CT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/342/rapport.md.
Rapportrad: CR, CS, CT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
