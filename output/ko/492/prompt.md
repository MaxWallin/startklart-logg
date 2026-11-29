Session 492 — Klicktest (bara läsning) i produktion efter deploy 491: Lahäll 12:9 med eldstaden mot östra väggen genom riktiga klick, fasadsteget 'Fasad mot öster', skorstensregistret i kundflödet (dator + iPhone). Ingen deploy. Max Godkänns 2026-11-11 (B-491, klicktest 492 ingick).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/492_klicktest_prod_491.md (3398 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet och högst en generering via UI-flödet. Ingen testsvit och ingen lokal server före kontrollen. Ingen chrome_preflight (förkontroll enligt specen). Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut och syns aldrig i bilderna. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_prod_492/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
YE — förkontroll
YF — klick i produktion
YG — avslut

Nyckelord:
YE: BASLINJE
YF: e2e_prod_492
YG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/492/rapport.md.
Rapportrad: YE, YF, YG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
