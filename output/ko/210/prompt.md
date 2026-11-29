Session 210 — Deploy av data: Rökrörsdiameter 150 mm för 48 Contura-produkter in i registret (Neon). Godkänd av Max i chatten 2026-10-19.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/210_rokror_48_in_i_registret.md (2909 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under JB, en gång, efter att IZ och JA är OK. Inga andra skrivningar mot Neon. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
JB:
python3 scripts/skriv_rokror_210.py --apply --bekrafta 48

Beteckningar:
IZ — baslinje och kontroll före
JA — skript med torrkörning
JB — skrivning och kontroll
JC — avslut

Nyckelord:
IZ: BASLINJE
JA: torrkörning
JB: rokror_diameter_mm
JC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/210/rapport.md.
Rapportrad: IZ, JA, JB, JC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
