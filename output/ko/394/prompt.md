Session 394 — Deploy-kontroll (bara läsning) av produktion efter deploy 390: fem kommuner (fem steg, fasadritning), steg 1-3 och faktarutan på dator och iPhone, planritningen och situationsplanen. Ingen deploy. Max 2026-11-04 17:0x (Macen nystartad, Godkänns).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/394_kontroll_prod_lasande.md (5111 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet och scripts/e2e_prod.py utan --skicka med --bas https://startklart.ai via omslag. Ingen testsvit före kontrollen. Chrome alltid med --no-proxy-server. Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_prod_394/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JM — förkontroll
JN — kontroll i produktion
JO — avslut

Nyckelord:
JM: BASLINJE
JN: e2e_prod_394
JO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/394/rapport.md.
Rapportrad: JM, JN, JO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
