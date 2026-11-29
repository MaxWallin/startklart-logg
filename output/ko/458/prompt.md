Session 458 — Kontroll (bara läsning) av produktion efter deploy 454: fem kommuner, fasadritning och kontrollplan ur zip, höjdreglaget 1,0 m (ny + befintlig), detaljrutan för branschstandard, rivning med vald byggnad. Ingen deploy. Max Godkänns 2026-11-09 (B-1109-3).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/458_kontroll_prod_lasande.md (5320 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet och scripts/e2e_prod.py utan --skicka med --bas https://startklart.ai via omslag. Ingen testsvit före kontrollen. Chrome alltid med --no-proxy-server. Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_prod_458/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
TB — förkontroll
TC — kontroll i produktion
TD — avslut

Nyckelord:
TB: BASLINJE
TC: e2e_prod_458
TD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/458/rapport.md.
Rapportrad: TB, TC, TD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
