Session 349 — Rättning av 347: nummerfältet med decimaltangentbord på iPhone (ersätter 348), dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/348b_nummerfalt_iphone_tangentbord.md (3136 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_block_enhet_heltal_185.py, tests/test_faltordning_341.py, tests/test_nummerfalt_347.py, tests/test_rivning_heltal_snurra_227.py

Beteckningar:
DL — rättning
DM — avslut

Nyckelord:
DL: TANGENTBORD
DM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/349/rapport.md.
Rapportrad: DL, DM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
