Session 223 — Rivningsflödet: bara pilotkommuner, Nej som standard, stavning (ej deployad).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/223_rivning_pilot_default_stavning.md (4635 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras utom enligt raden Tillatna testandringar.
Tillatna testandringar: förväntad text med rättad stavning och förvalt Nej i rivningsflödets tester (se specen)
 Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. ScheduleWakeup, Monitor och bakgrundskommandon får aldrig användas. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
LF — baslinje
LG — bara pilotkommunerna
LH — Nej som standard
LI — stavning
LJ — avslut

Nyckelord:
LF: BASLINJE
LG: pilotkommun
LH: förvalt
LI: stavning
LJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/223/rapport.md.
Rapportrad: LF, LG, LH, LI, LJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
