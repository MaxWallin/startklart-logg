Session 406 — Regelregister (grund) + kontrollplan eldstad enligt facit, tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/406_regelregister_kontrollplan.md (6682 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna nedan och bara där de låser gamla kontrollplanrader; inga tester tas bort eller skippas. Hela sviten och scripts/svit.sh körs INTE. Kundens namn och e-post lagras aldrig. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_eldstad_bristlista.py

Beteckningar:
LD — baslinje och källfiler
LE — regelregistret
LF — kontrollplanen
LG — bild och avslut

Nyckelord:
LD: BASLINJE
LE: regelregister
LF: kontrollplan
LG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/406/rapport.md.
Rapportrad: LD, LE, LF, LG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
