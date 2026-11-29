Session 529b — Deploy av data i Neon (yttermått 2 skorstenar, Max B-529-data) + skorstensbredd justerbar i fasadsteget + Justera skorsten / Justera tak. Ingen deploy av kod.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/529b_skorsten_bredd.md (4827 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT utom ADT --apply enligt specen. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler, data/byggr rörs inte. Sviten för Playwright: bara de egna testfilerna. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt — läs ALDRIG inloggningsuppgifter. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_fasad_bredd_526.py (från 526, ej deployad); nya filen tests/test_skorsten_bredd_529.py

Beteckningar:
ADS — kod
ADT — data
ADU — dokument
ADV — avslut

Nyckelord:
ADS: Justera skorsten
ADT: yttermatt_bredd_m
ADU: STATUS
ADV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/529b/rapport.md.
Rapportrad: ADS, ADT, ADU, ADV
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
