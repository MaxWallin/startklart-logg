Session 528b — Innervägg: avstånd med − / + (5 cm) i steg 3, ritas på planritningen (Max 08:10). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/528b_innervagg_knappar.md (4546 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler, data/byggr rörs inte. Sviten för Playwright: bara de egna testfilerna. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_innervagg_matt_528.py får ändras (528 ej deployad); ny fil tests/test_innervagg_knappar_528b.py

Beteckningar:
ADW — ändring
ADX — dokument
ADY — avslut

Nyckelord:
ADW: innervagg_avstand_m
ADX: STATUS
ADY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/528b/rapport.md.
Rapportrad: ADW, ADX, ADY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
