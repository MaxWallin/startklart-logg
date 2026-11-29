Session 403 — Ny invändig rökkanal valbar igen (som före 396), tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/403_invandig_valbar_igen.md (4894 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Backend oförändrad. Befintliga tester ändras bara i filerna nedan och bara där de låser att invändig är disabled/Kommer snart; inga tester tas bort eller skippas. Hela sviten och scripts/svit.sh körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_fyra_andringar_396.py, tests/test_frontend_klick.py

Beteckningar:
KS — baslinje och kartläggning
KT — återställning och tester
KU — bild och avslut

Nyckelord:
KS: BASLINJE
KT: invandig
KU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/403/rapport.md.
Rapportrad: KS, KT, KU
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
