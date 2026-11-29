Session 247 — Deploy-kontroll (bara läsning) av produktion: Österåkers rivningshandlingar och fem kommuner. Ingen deploy. Godkänd av Max i chatten 2026-10-22 09:00.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/247_kontroll_prod_lasande.md (4057 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, scripts/e2e_prod.py utan --skicka med --bas https://startklart.ai och POST /api/mejl/forhandsvisa (ska ge 404). Mot Neon bara SELECT. Inga mejl. Hemligheter skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
PA — förkontroll
PB — kontroll i produktion
PC — avslut

Nyckelord:
PA: BASLINJE
PB: e2e_prod_247
PC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/247/rapport.md.
Rapportrad: PA, PB, PC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
