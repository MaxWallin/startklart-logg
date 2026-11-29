Session 191 — Nattens prio 1 dagtid på grenen natt/2026-10-19: hooken, Neon-vakten, baslinjen, granska_kort. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/191_natt_prio1_dagtid.md (4057 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Allt på grenen natt/2026-10-19, ingen commit eller push på main. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py, data/byggr/*.json och de genererade handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
GN — baslinje och gren
GO — hooken delar upp sammansatta kommandon
GP — Neon-vakten egen loggfil
GQ — ospårade filer i baslinjen
GR — granska_kort pålitlig
GS — svit och avslut

Nyckelord:
GN: BASLINJE
GO: segment
GP: neon_vakt.log
GQ: scheduled_tasks.lock
GR: head-fore
GS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/191/rapport.md.
Rapportrad: GN, GO, GP, GQ, GR, GS
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-19 och origin/main (VPS ej kontrollerad).
