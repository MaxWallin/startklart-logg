Session 335 — Deploy-kontroll (bara läsning) av produktion efter deploy 334: fem kommuner, steg 3 på iPhone, 0117 invid ytterväggen. Ingen deploy. Godkänd av Max i chatten 2026-10-30.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/335_kontroll_prod_lasande.md (3947 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet och scripts/e2e_prod.py utan --skicka med --bas https://startklart.ai via omslag. Ingen testsvit före kontrollen. Chrome alltid med --no-proxy-server. Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
BV — förkontroll
BW — kontroll i produktion
BX — avslut

Nyckelord:
BV: BASLINJE
BW: e2e_prod_335
BX: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/335/rapport.md.
Rapportrad: BV, BW, BX
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
