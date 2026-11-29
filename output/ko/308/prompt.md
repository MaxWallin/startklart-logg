Session 308 — Utredning: Chrome i kön och Macens webbläsare tappar nätet (mätning)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/308_chrome_nat_utredning.md (4443 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT, inga systemändringar (ingen sudo). Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten med bash scripts/svit.sh 308 via nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. Ingen produktkod ändras.

Beteckningar:
YK — mätverktyg och mätning före sviten
YL — under och efter sviten
YM — slutsats, tester och avslut

Nyckelord:
YK: natdiagnos
YL: netlog
YM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/308/rapport.md.
Rapportrad: YK, YL, YM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
