Session 533 — Exempeltrakt 't.ex. BRYGGAN' i stället för STOCKHOLM (Max 12:45). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/533_trakt_exempel.md (2141 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler, data/byggr rörs inte. Sviten för Playwright: bara de egna testfilerna. Befintliga tester ändras bara enligt specen. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tester som kontrollerar gamla exempeltexten STOCKHOLM (Max 12:45), redovisas; ny fil tests/test_trakt_exempel_533.py

Beteckningar:
AEM — ändring
AEN — dokument
AEO — avslut

Nyckelord:
AEM: BRYGGAN
AEN: STATUS
AEO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/533/rapport.md.
Rapportrad: AEM, AEN, AEO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
