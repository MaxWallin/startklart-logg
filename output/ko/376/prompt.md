Session 376 — Max 2026-11-03: stegmätaren med fem steg, sektionen Fastighet bort ur steg 2, gränspunkterna bort ur situationsplanen, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/376_steg2_stegmatare_granspunkter.md (4613 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Testfiler ändras bara enligt specen; kräver en annan testfil ändring: STOPP och lista den. Hela sviten körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/e2e_376/. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_nummerfalt_347.py, tests/test_stegmatare_rokkanal.py, tests/test_fasad_forhandsvisning.py, scripts/snapshot_161.py

Beteckningar:
HC — stegmätaren fem steg
HD — sektionen Fastighet bort
HE — gränspunkter bort
HF — tester, bilder, avslut

Nyckelord:
HC: FEMSTEG
HD: FASTIGHET
HE: GRANSPUNKT
HF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/376/rapport.md.
Rapportrad: HC, HD, HE, HF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
