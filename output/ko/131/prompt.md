Session 131 — Fasadritning: ritmotor i skala 1:100 ur Lantmäteriets byggnad och givna mått. Inte inkopplad i flödet. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/131_fasadritning_ritmotor.md (7831 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Ny produktkod bara i nya filer under startklart/generators/; inget under startklart/routes/ eller static/, inget ändrat flöde. Inget test får ändras, tas bort eller skippas. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
Y1 — baslinje
Y2 — byggnadens mått ur Lantmäteriet
Y3 — ritmotorn
Y4 — tester för ritmotorn
Y5 — riktiga byggnader i fem kommuner
Y6 — hela sviten och dokumenten
Y7 — commits, granskning, spegling

Nyckelord:
Y1: BASLINJE
Y2: minimum_rotated_rectangle
Y3: rita_fasadritning
Y4: test_fasadritning_y4
Y5: matt.txt
Y6: passed
Y7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/131/rapport.md.
Rapportrad: Y1, Y2, Y3, Y4, Y5, Y6, Y7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
