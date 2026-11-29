Session 186 — Bevis för snurran vid Handlingar i kundflödet. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/186_snurra_kundflode_bevis.md (2378 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py, data/byggr/*.json och de genererade PDF-handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
FR — baslinje
FS — Playwright-test i kundflödet
FT — svit och avslut

Nyckelord:
FR: BASLINJE
FS: kund_snurra.png
FT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/186/rapport.md.
Rapportrad: FR, FS, FT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
