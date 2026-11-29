Session 331 — Steg 3 på mobil: automatisk zoom runt eldstaden + 'Visa hela huset', dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/331_mobilzoom_steg3.md (4705 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP efter BK. Hela sviten körs INTE; berörda testfiler med lokal server, 0 failed och 0 skipped. Dator (>= 768 px) oförändrad. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
BK — ändring
BL — avslut

Nyckelord:
BK: BASLINJE
BL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/331/rapport.md.
Rapportrad: BK, BL
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
