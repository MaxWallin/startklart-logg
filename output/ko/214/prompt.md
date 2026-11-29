Session 214 — Deploy av data: Rökrörsdiameter 150 mm för 8 Jøtul F 305 in i registret (Neon). Godkänd av Max i chatten 2026-10-20.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/214_rokror_jotul_f305_in.md (2708 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under KF, en gång, efter att KD och KE är OK. Inga andra skrivningar mot Neon. Inget befintligt test ändras. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
KF:
python3 scripts/skriv_rokror_214.py --apply --bekrafta 8

Beteckningar:
KD — baslinje och kontroll före
KE — skript med torrkörning
KF — skrivning och kontroll
KG — avslut

Nyckelord:
KD: BASLINJE
KE: torrkörning
KF: rokror_diameter_mm
KG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/214/rapport.md.
Rapportrad: KD, KE, KF, KG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
