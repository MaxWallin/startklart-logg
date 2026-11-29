Session 521 — Kartläggning: konstruktionshandling i kundflödet (uppladdning bort, gul påminnelse när vikt saknas), Max 2026-11-13. Bara läsning.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/521_kartlagg_konstruktionshandling.md (2562 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ingen kod, inga tester, ingen data ändras. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Läs aldrig inloggningsuppgifter. Effektivt. Avsluta utan frågor.

Tillatna testandringar: inga

Beteckningar:
ACW — nuläge
ACX — tester och förslag

Nyckelord:
ACW: konstruktionshandling
ACX: 522

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/521/rapport.md.
Rapportrad: ACW, ACX
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
