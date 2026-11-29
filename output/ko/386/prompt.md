Session 386 — Deploy av data: Contura-rökrör 150 mm som riktig uppgift i registret (Neon), 124 rader. Godkänd av Max i chatten 2026-11-04 10:40.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/386_deploy_data_rokror_contura.md (3194 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under IK, en gång, efter att IJ är OK. Inga andra skrivningar mot Neon (återställningsskriptet bara dry-run). Inget befintligt test ändras. Ingen testsvit. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller läsande ssh). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
IK:
python3 scripts/skriv_rokror_384.py --apply --bekrafta 124

Beteckningar:
IJ — baslinje och kontroll före
IK — skrivning och kontroll
IL — avslut

Nyckelord:
IJ: BASLINJE
IK: rokror_diameter_mm
IL: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/386/rapport.md.
Rapportrad: IJ, IK, IL
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
