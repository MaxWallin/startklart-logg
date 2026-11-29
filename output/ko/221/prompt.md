Session 221 — Deploy av data: Rökrörsdiameter för 24 Jøtul (ur rokror_217.csv) in i registret (Neon). Godkänd av Max i chatten 2026-10-20.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/221_rokror_jotul_24_in.md (3216 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under KX, en gång, efter att KV och KW är OK. Inga andra skrivningar mot Neon. Inget befintligt test ändras. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
KX:
python3 scripts/skriv_rokror_221.py --apply --bekrafta 24

Beteckningar:
KV — baslinje och kontroll före
KW — skript med torrkörning
KX — skrivning och kontroll
KY — avslut

Nyckelord:
KV: BASLINJE
KW: torrkörning
KX: rokror_diameter_mm
KY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/221/rapport.md.
Rapportrad: KV, KW, KX, KY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
