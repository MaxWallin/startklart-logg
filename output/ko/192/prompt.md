Session 192 — STATUS PER BETECKNING för bokstavsbeteckningar, på grenen natt/2026-10-19. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/192_status_beteckning.md (2400 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Allt på grenen natt/2026-10-19, ingen commit, merge eller push på main. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py, data/byggr/*.json och de genererade handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
GT — baslinje på grenen
GU — rubrikmatchning för bokstavsbeteckningar
GV — svit och avslut

Nyckelord:
GT: BASLINJE
GU: _rubrik_status
GV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/192/rapport.md.
Rapportrad: GT, GU, GV
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-19 och origin/main (VPS ej kontrollerad).
