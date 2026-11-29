Session 198 — Ihopslagning natt/2026-10-19b med main + startsidan ('Riva' bort, ny Eldstad-text). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/198_merge_och_startsida.md (3427 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Arbete på main; push först när hela sviten är grön. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py, data/byggr/*.json och de genererade handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
HN — baslinje
HO — merge med hel STATUS.md
HP — startsidan
HQ — svit, push och avslut

Nyckelord:
HN: BASLINJE
HO: merge
HP: Kommer snart
HQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/198/rapport.md.
Rapportrad: HN, HO, HP, HQ
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-19b och origin/main (VPS ej kontrollerad).
