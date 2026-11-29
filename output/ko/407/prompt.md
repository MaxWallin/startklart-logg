Session 407 — Regel skorstenshöjd över tak enligt NVI 3000 (regelregistret), tester, ingen UI-ändring, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/407_regel_skorstenshojd_nvi3000.md (3954 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas. Generatorer, routes och UI ändras inte. Hela sviten och scripts/svit.sh körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
LH — baslinje
LI — regeln
LJ — avslut

Nyckelord:
LH: BASLINJE
LI: NVI
LJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/407/rapport.md.
Rapportrad: LH, LI, LJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
