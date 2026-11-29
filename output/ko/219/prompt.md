Session 219 — Steg 2: dölj stosens ledtext vid förifylld rökrörsdiameter, text enligt installationsanvisningen (ej deployad).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/219_stosledtext_anvisningstext.md (3362 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras utom enligt raden Tillatna testandringar.
Tillatna testandringar: tests/test_rokror_forifyllning_211.py (bara den förväntade texten)
Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
KO — baslinje
KP — ändring
KQ — kontroll
KR — avslut

Nyckelord:
KO: BASLINJE
KP: installationsanvisningen
KQ: e2e_219
KR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/219/rapport.md.
Rapportrad: KO, KP, KQ, KR
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
