Session 189 — Rutan med eldstadens mått under modellvalet i steg 2. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/189_eldstad_matt_ruta.md (3940 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py, data/byggr/*.json och de genererade PDF-handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
GD — baslinje och källan för rökgastemperaturen
GE — rutan
GF — svit
GG — avslut

Nyckelord:
GD: BASLINJE
GE: Nominell effekt
GF: passed
GG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/189/rapport.md.
Rapportrad: GD, GE, GF, GG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
