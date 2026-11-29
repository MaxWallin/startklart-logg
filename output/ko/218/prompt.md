Session 218 — Rökrörsdiameter för 40 Jøtul utan källa: sök på nobb.no med Playwright (ingen skrivning). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/218_rokror_jotul_nobb_sok.md (3656 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB, data/byggr/*.json eller frontend. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, webbhämtning bara nobb.no och cdn.byggtjeneste.no enligt KL. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
KK — baslinje
KL — sökning
KM — provlista
KN — avslut

Nyckelord:
KK: BASLINJE
KL: nobb.no
KM: rokror_218.csv
KN: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/218/rapport.md.
Rapportrad: KK, KL, KM, KN
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
