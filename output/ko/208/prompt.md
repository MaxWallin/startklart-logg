Session 208 — Steg C: förifyll rökrörsdiametern i steg 2 när registret har värdet. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/208_rokror_forifyllning.md (3030 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Arbete på main. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JD — baslinje
JE — förifyllning
JF — tester och skärmbilder
JG — avslut

Nyckelord:
JD: BASLINJE
JE: tillverkarens uppgift
JF: rokror_forifylld.png
JG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/208/rapport.md.
Rapportrad: JD, JE, JF, JG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
