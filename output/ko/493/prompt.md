Session 493 — Verktyg: Playwright-origins för de adresser StartKlarts egna sidor laddar (unpkg.com m.fl.), inom Claudes mandat från Max 2026-11-11. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/493_playwright_origins_lagrisk.md (3205 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot produktionen bara GET (och en headless sidladdning utan klick enligt YI), mot Neon inget. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Ingen produktionskod ändras. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE. Hemligheter och pilotkoder skrivs aldrig ut. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
YH — inventering
YI — lägga till
YJ — avslut

Nyckelord:
YH: BASLINJE
YI: unpkg
YJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/493/rapport.md.
Rapportrad: YH, YI, YJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
