Session 179 — Snabbare Handlingar: cache per fastighet, parallella Lantmäteri-anrop och förvärmning. Godkänt av Max i chatten 2026-10-17. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/179_snabbare_handlingar.md (3707 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py, data/byggr/*.json och handlingarnas innehåll ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
EN — baslinje
EO — cache per fastighet
EP — parallella anrop och förvärmning
EQ — mätning och bevis
ER — svit och avslut

Nyckelord:
EN: BASLINJE
EO: cache_fastighet
EP: ThreadPoolExecutor
EQ: tid_efter
ER: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/179/rapport.md.
Rapportrad: EN, EO, EP, EQ, ER
Sist i rapporten: HEAD lokalt, origin/main och VPS.
