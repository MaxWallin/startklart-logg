Session 227 — Rivningsflödet i nivå med eldstad: pilotruta, heltal, snurra, regressionstest (ej deployad).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/227_rivning_paritet_eldstad.md (3686 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. ScheduleWakeup får aldrig användas; sviten i en process med run_in_background och Monitor. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
LX — baslinje
LY — pilotruta
LZ — heltal och snurra
MA — regressionstest bedömning
MB — avslut

Nyckelord:
LX: BASLINJE
LY: pilotruta
LZ: heltal
MA: kombinationer
MB: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/227/rapport.md.
Rapportrad: LX, LY, LZ, MA, MB
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
