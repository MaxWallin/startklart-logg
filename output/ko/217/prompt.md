Session 217 — Rättning av provlistan rokror_215.csv: källraden för F 370-serien och variantkontroll (ingen skrivning). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/217_rokror_kallrad_rattning.md (3024 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB, data/byggr/*.json eller frontend. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning (bara cachade PDF:er). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
KH — baslinje
KI — rättning
KJ — avslut

Nyckelord:
KH: BASLINJE
KI: rokror_217.csv
KJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/217/rapport.md.
Rapportrad: KH, KI, KJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
