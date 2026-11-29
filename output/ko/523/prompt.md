Session 523 — Exempel-planritning Lahäll 12:9 till kommunmejlet + bildkontroll av 522 genom riktigt flöde. Bara lokalt.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/523_exempel_planritning.md (3125 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern (ingen ssh), inget mot produktionen (startklart.ai), mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ingen kod, inga tester, ingen data ändras; bara filer under output/. Hemligheter och pilotkoder skrivs aldrig ut. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Läs aldrig inloggningsuppgifter. Effektivt. Avsluta utan frågor.

Tillatna testandringar: inga

Beteckningar:
ADB — exempel-planritning
ADC — 522 genom riktigt flöde

Nyckelord:
ADB: Planritning_exempel_Lahall_12_9
ADC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/523/rapport.md.
Rapportrad: ADB, ADC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
