Session 512c — Omkörning av 512b (API-fel): slutför skorstenslistan ofiltrerad + NVI-DoP i handlingarna, börja med git status/diff. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/512c_skorstenslista_ofiltrerad_omkorning.md (6355 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). ALDRIG git stash, reset eller checkout som kastar ändringar. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat utom skorstenslistans filtrering (Max 2026-11-12). E-tjänstfält oförändrade. Inga befintliga tester ändras, tas bort eller skippas, utom enligt raden Tillatna testandringar. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: enligt specens Regler (filtreringstester till ofiltrerad förväntan, Max 2026-11-12; test_skorstenar_ofiltrerade_500 skärps; tests/test_skorstenslista_ofiltrerad_512.py (ny i 512b, ocommittad))

Beteckningar:
ABS — kartläggning och rättning
ABT — avslut

Nyckelord:
ABS: ofiltrerad
ABT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/512c/rapport.md.
Rapportrad: ABS, ABT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
