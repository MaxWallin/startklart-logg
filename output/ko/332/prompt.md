Session 332 — Steg 3: ingen fråga om innervägg när eldstaden står nära/invid ytterväggen, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/332_ingen_fraga_vid_yttervagg.md (4550 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP efter BM. Hela sviten körs INTE; berörda testfiler med lokal server, 0 failed och 0 skipped. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
BM — kartläggning, rättning och tester
BN — avslut

Nyckelord:
BM: BASLINJE
BN: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/332/rapport.md.
Rapportrad: BM, BN
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
