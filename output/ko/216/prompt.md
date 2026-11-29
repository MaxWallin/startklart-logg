Session 216 — Nattens prio 1 dagtid på grenen natt/2026-10-20: regression fem kommuner mot lokal server. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/216_natt_regression_dagtid.md (2858 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Allt på grenen natt/2026-10-20, ingen commit eller push på main. Ingen ändring i DB, data/byggr/*.json eller frontend. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, inga anrop mot produktionssidan. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JZ — baslinje och gren
KA — regressionsskript
KB — körning
KC — avslut

Nyckelord:
JZ: BASLINJE
KA: regression
KB: KUNDFLODE
KC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/216/rapport.md.
Rapportrad: JZ, KA, KB, KC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
