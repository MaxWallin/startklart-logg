Session 517 — Kartläggning: visningsnamn 'NVI 3000' i stället för 'NVI 3000 T450' och vad 'NVI 3000 T450 Combi' är (Max B-NVI-namn Godkänns). Bara läsning.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/517_nvi_namn_kartlaggning.md (2415 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT, ingen skrivning till R2. Stäng aldrig av TLS-verifiering. Ingen kod, inga tester, ingen data ändras. Webb bara nvi.se, bara läsning. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Läs aldrig inloggningsuppgifter. Effektivt. Avsluta utan frågor.

Tillatna testandringar: inga

Beteckningar:
ACJ — Combi och namn i registret
ACK — var namnet används och förslag

Nyckelord:
ACJ: Combi
ACK: UPDATE

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/517/rapport.md.
Rapportrad: ACJ, ACK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
