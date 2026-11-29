Session 215 — Rökrörsdiameter för övriga 64 Jøtul: hämtning och provlista (ingen skrivning). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/215_rokror_jotul_resten.md (3347 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB, data/byggr/*.json eller frontend. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, webbhämtning bara enligt JW. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JV — baslinje
JW — manifest och hämtning
JX — provlista
JY — avslut

Nyckelord:
JV: BASLINJE
JW: manifest
JX: rokror_215.csv
JY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/215/rapport.md.
Rapportrad: JV, JW, JX, JY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
