Session 522 — Konstruktionshandling i kundflödet: ingen uppladdning efter eldstadsvalet, gul påminnelse i sista steget när vikt saknas (Max 2026-11-13). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/522_kh_kundflode.md (4205 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) och startklart/ oförändrade. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: inga (bara ny fil tests/test_kh_kundflode_522.py)

Beteckningar:
ACY — regelexpert och ändring
ACZ — dokument
ADA — avslut

Nyckelord:
ACY: ELD_TUNG_ELDSTAD_KG
ACZ: STATUS
ADA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/522/rapport.md.
Rapportrad: ACY, ACZ, ADA
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
