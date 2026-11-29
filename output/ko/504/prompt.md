Session 504 — Kön: deploy utanför 07:00-22:59 när DEPLOY_GODKAND har raden 'nattfonster: ja' (Max godkänt i chatten). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/504_nattfonster_deploy.md (2688 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler, data/byggr och startklart/ rörs inte. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Starta inte om bevakaren eller launchd. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: bara nya testfall för bevakaren (befintliga ändras inte)

Beteckningar:
AAA — ändring och test
AAB — avslut

Nyckelord:
AAA: nattfonster
AAB: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/504/rapport.md.
Rapportrad: AAA, AAB
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
