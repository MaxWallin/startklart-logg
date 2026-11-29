Session 383 — Presentationsbilder lokalt till mötet 2026-11-05: steg 1-4, sista sidan och PDF:er ur zip från lokal server (kod = produktion 259b753). Inget mot produktion.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/383_presentationsbilder_lokalt.md (3902 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod och inga tester ändras. Inget mot produktionen, ingen ssh. Lokal server bara via bash scripts/k.sh bash scripts/server.sh start|stop. Ingen testsvit. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/pres_383/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
IB — förkontroll
IC — bilder
ID — avslut

Nyckelord:
IB: BASLINJE
IC: pres_383
ID: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/383/rapport.md.
Rapportrad: IB, IC, ID
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
