Session 351 — Deploy-kontroll (bara läsning) av produktion efter deploy 350: fem kommuner, nummerfältet i steg 1 på iPhone. Ingen deploy. Godkänd av Max i chatten 2026-10-31.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/351_kontroll_prod_lasande.md (3796 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet och scripts/e2e_prod.py utan --skicka med --bas https://startklart.ai via omslag. Ingen testsvit före kontrollen. Chrome alltid med --no-proxy-server. Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
DS — förkontroll
DT — kontroll i produktion
DU — avslut

Nyckelord:
DS: BASLINJE
DT: e2e_prod_351
DU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/351/rapport.md.
Rapportrad: DS, DT, DU
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
