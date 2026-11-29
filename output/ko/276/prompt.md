Session 276 — Deploy-kontroll (bara läsning) av produktion efter deploy 275: fem kommuner och extra kontroller. Ingen deploy. Godkänd av Max i chatten 2026-10-25.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/276_kontroll_prod_lasande.md (5061 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet, scripts/e2e_prod.py utan --skicka med --bas https://startklart.ai och POST /api/mejl/forhandsvisa (ska ge 404). Ingen testsvit före kontrollen. Chrome alltid med --no-proxy-server. Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
TR — förkontroll
TS — kontroll i produktion
TT — avslut

Nyckelord:
TR: BASLINJE
TS: e2e_prod_276
TT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/276/rapport.md.
Rapportrad: TR, TS, TT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
