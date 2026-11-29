Session 329 — Steg 3 på iPhone: flamma i stället för E, A/B/C som text i de skuggade områdena, decimalkomma, valda svar syns, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/329c_iphone_steg3_flamma_abc.md (6088 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP efter BG. Hela sviten körs INTE; berörda testfiler med lokal server, 0 failed och 0 skipped. Bara static/js/eldstad.js och static/css/main.css ändras (plus nya tester och STATUS). Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
BG — ändring
BH — avslut

Nyckelord:
BG: BASLINJE
BH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/329/rapport.md.
Rapportrad: BG, BH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
