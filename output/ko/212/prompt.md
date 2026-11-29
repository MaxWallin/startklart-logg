Session 212 — Rökrörsdiameter för Jøtul ur installationsanvisningar i NOBB: hämtning, provlista och täckning (ingen skrivning). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/212_rokror_jotul_nobb.md (3499 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB, data/byggr/*.json eller frontend. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, webbhämtning bara enligt JI. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JH — baslinje
JI — hämtning från NOBB
JJ — provlista och täckning
JK — avslut

Nyckelord:
JH: BASLINJE
JI: byggtjeneste
JJ: rokror_212.csv
JK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/212/rapport.md.
Rapportrad: JH, JI, JJ, JK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
