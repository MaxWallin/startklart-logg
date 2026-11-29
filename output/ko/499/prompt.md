Session 499 — Kartläggning (ingen kodändring): ny layout för fasadritningen med två A3-blad och namnruta (Max 'Den ska vi ha'). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/499_kartlagg_fasadritning_tva_blad.md (4274 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Ingen kod i startklart/ eller static/ ändras. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
ZG — kartläggning
ZH — förslag, avslut

Nyckelord:
ZG: BASLINJE
ZH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/499/rapport.md.
Rapportrad: ZG, ZH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
