Session 505b — Fasadritningen blad 1: utanpåliggande skorsten utanför gaveln, inte på gavellinjen. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/505b_skorsten_utanfor_gavel.md (2920 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Inga befintliga tester ändras, tas bort eller skippas, utom enligt raden Tillatna testandringar. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (nya testfall, inget mildras; test_505 bara enligt specen)

Beteckningar:
AAJ — rättning och test
AAK — avslut

Nyckelord:
AAJ: utanpaliggande
AAK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/505b/rapport.md.
Rapportrad: AAJ, AAK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
