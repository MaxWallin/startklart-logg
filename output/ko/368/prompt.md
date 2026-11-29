Session 368 — Steg 3 på dator (flamma och etiketter på rätt plats) och radering av natt-grenar 2026-10-27..29, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/368_steg3_dator_grenar.md (4082 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget utöver de tre grenarna i specen. Befintliga testfiler ändras inte; kräver en testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_368/. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
GB — canvas = overlay
GC — tester, bilder och grenar
GD — avslut

Nyckelord:
GB: OVERLAY
GC: BILDER
GD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/368/rapport.md.
Rapportrad: GB, GC, GD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
