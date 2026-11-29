Session 225 — Deploy av data: Rökrörsdiameter för 24 Jøtul (ur rokror_217.csv) in i registret (Neon). Godkänd av Max i chatten 2026-10-20 (09:40 och 16:20; ersätter 221 som kön avvisade).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/225_rokror_jotul_24_in.md (3556 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under LP, en gång, efter att LN och LO är OK. Inga andra skrivningar mot Neon. Inget befintligt test ändras. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller bakgrundskommandon. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
LP:
python3 scripts/skriv_rokror_225.py --apply --bekrafta 24

Beteckningar:
LN — baslinje och kontroll före
LO — skript med torrkörning
LP — skrivning och kontroll
LQ — avslut

Nyckelord:
LN: BASLINJE
LO: torrkörning
LP: rokror_diameter_mm
LQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/225/rapport.md.
Rapportrad: LN, LO, LP, LQ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
