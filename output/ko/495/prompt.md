Session 495 — Kartläggning (ingen kodändring): 'Avstånd cc skorsten–nock' 4,05 m i fasadsteget men 3,75 m i PDF:en för samma flöde (fynd i 494). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/495_kartlagg_cc_avstand_ui_pdf.md (2913 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Ingen kod i startklart/ eller static/ ändras. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
YN — reproduktion och orsak
YO — förslag, avslut

Nyckelord:
YN: BASLINJE
YO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/495/rapport.md.
Rapportrad: YN, YO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
