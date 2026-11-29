Session 209 — Deploy av data: Läs in 13 hämtade vikter i registret (Neon). Godkänd av Max i chatten 2026-10-19.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/209_vikter_in_i_registret.md (2913 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Skrivning mot Neon bara med kommandot under IX, en gång, efter att IV och IW är OK. Inga andra skrivningar mot Neon. Inget test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh). Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
IX:
python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_202.csv --apply --bekrafta 13

Beteckningar:
IV — baslinje och kontroll före
IW — torrkörning
IX — skrivning och kontroll
IY — avslut

Nyckelord:
IV: BASLINJE
IW: torrkörning
IX: vikt_kg
IY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/209/rapport.md.
Rapportrad: IV, IW, IX, IY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
