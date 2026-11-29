Session 494 — Omkörning av klicktest 492 (bara läsning) i produktion efter deploy 491, nu med unpkg.com i Playwright-origins: Lahäll 12:9 öster genom riktiga klick, fasadsteget 'Fasad mot öster', skorstensregistret (dator + iPhone). Ingen deploy. Max B-492 'ja' 2026-11-11.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/494_klicktest_prod_omkorning.md (3483 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh, ingen docker). Mot produktionen bara GET, Playwright genom webbgränssnittet och högst en generering via UI-flödet. Ingen testsvit och ingen lokal server före kontrollen. Ingen chrome_preflight (förkontroll enligt specen). Stäng aldrig av TLS-verifiering. Mot Neon bara SELECT. Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut och syns aldrig i bilderna. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_prod_494/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
YK — förkontroll
YL — klick i produktion
YM — avslut

Nyckelord:
YK: BASLINJE
YL: e2e_prod_494
YM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/494/rapport.md.
Rapportrad: YK, YL, YM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
