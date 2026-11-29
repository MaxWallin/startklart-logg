Session 142 — Varning för valfria fält, granskningsverktygen, loggrotation, miljö i tester, e2e-flaggor och gallring av gamla projektmappar. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/142_valfria_falt_verktyg_gallring.md (6968 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Montörsflödet (KUNDFLODE=0) oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Inget befintligt test får ändras, tas bort eller skippas. Ingenting raderas med rm; gallringen flyttar mappar enligt AI6. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'; en skärmbild är bevis först när du öppnat den med Read och beskrivit den. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AI1 — baslinje
AI2 — varning för valfria fält
AI3 — granskningsverktygen
AI4 — loggrotation och miljö i tester
AI5 — e2e-flaggor och pilotrutans markör
AI6 — gallring av gamla projektmappar
AI7 — riktig körning
AI8 — svit, dokument, commits, granskning

Nyckelord:
AI1: BASLINJE
AI2: saknar handling
AI3: COMMITS
AI4: conftest
AI5: data-pilotbox
AI6: gallring_142
AI7: e2e_142
AI8: passed

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/142/rapport.md.
Rapportrad: AI1, AI2, AI3, AI4, AI5, AI6, AI7, AI8
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS på d2854f9, kontrolleras inte).
