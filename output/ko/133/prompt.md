Session 133 — Fasadritning: väderstreck, planskiss med skorsten, beteckningens skrivsätt, skorstenens beskrivning, formvarning. Inte inkopplad i flödet. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/133_fasadritning_vaderstreck_plan.md (5997 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Ändringar bara i startklart/generators/fasadritning.py (och fasad_geometri.py), scripts/e2e_131_fasad.py och en ny testfil; inget under startklart/routes/ eller static/, inget ändrat flöde. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AA1 — baslinje
AA2 — beteckningens skrivsätt
AA3 — väderstreck
AA4 — planskiss
AA5 — skorstenens beskrivning och formvarning
AA6 — riktiga byggnader
AA7 — svit, dokument, commits, granskning

Nyckelord:
AA1: BASLINJE
AA2: Lahäll
AA3: fasad_vaderstreck
AA4: norrpil
AA5: formavvikelse
AA6: e2e_133
AA7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/133/rapport.md.
Rapportrad: AA1, AA2, AA3, AA4, AA5, AA6, AA7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
