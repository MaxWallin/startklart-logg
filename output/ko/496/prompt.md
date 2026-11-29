Session 496 — Rättning + text: samma 'Avstånd cc skorsten–nock' i fasadsteget som i PDF:en (klampning mot inre linjen även i förhandsvisningen) och etikett + Not 1 när skorstenen står under nock. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/496_cc_klamp_not_under_nock.md (4823 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: inga befintliga; nya filer tests/test_cc_samma_ui_pdf_496.py och tests/test_not_under_nock_496.py

Beteckningar:
YP — samma cc i fasadsteget och PDF:en
YQ — skorsten under nock: etikett + Not 1
YR — avslut

Nyckelord:
YP: klampa_till_inre
YQ: Not 1
YR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/496/rapport.md.
Rapportrad: YP, YQ, YR
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
