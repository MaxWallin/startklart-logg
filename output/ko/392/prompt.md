Session 392 — Deploy av data: rökrör 150 mm för 37 Contura med entydigt stosmått 150 (session 391) i registret (Neon). Godkänd av Max i chatten 2026-11-04 (fråga 10).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/392_deploy_data_contura37.md (3296 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under JH, en gång, efter att JG är OK. Inga andra skrivningar mot Neon (återställningsskriptet bara dry-run). Inget befintligt test ändras, nya bara i tests/test_skriv_rokror_392.py. Ingen testsvit, ingen deploy av kod, inga mejl, inga kommandon mot servern. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
JH:
python3 scripts/skriv_rokror_392.py --apply --bekrafta 37

Beteckningar:
JG — baslinje, skript och torrkörning
JH — skrivning och kontroll
JI — avslut

Nyckelord:
JG: BASLINJE
JH: rokror_diameter_mm
JI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/392/rapport.md.
Rapportrad: JG, JH, JI
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
