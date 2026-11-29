Session 136 — Rättningar efter 135: takformsbilderna, mobilbredd, kommunnamn, skorstenens läge och utanpåliggande skorsten. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/136_takbilder_skorstenslage.md (5823 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Montörsflödet (KUNDFLODE=0) oförändrat. Bilderna ritas inte om. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'; en skärmbild är bevis först när du öppnat den med Read och beskrivit den. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AD1 — baslinje
AD2 — takformsbilderna
AD3 — mobilbredd
AD4 — kommunnamnet
AD5 — skorstenens läge och utanpåliggande skorsten
AD6 — riktig körning
AD7 — svit, dokument, commits, granskning

Nyckelord:
AD1: BASLINJE
AD2: naturalWidth
AD3: scrollWidth
AD4: Danderyds kommun
AD5: placement_x
AD6: e2e_136
AD7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/136/rapport.md.
Rapportrad: AD1, AD2, AD3, AD4, AD5, AD6, AD7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
