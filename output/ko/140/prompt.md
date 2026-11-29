Session 140 — Pilotrutan i kundflödet med Max godkända text, och pulpettak i spegelvänd gavelvy. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/140_pilotruta_pulpettak.md (4825 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Montörsflödet (KUNDFLODE=0) oförändrat. Pilotrutans text ändras inte med ett tecken. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'; en skärmbild är bevis först när du öppnat den med Read och beskrivit den. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AG1 — baslinje
AG2 — pilotrutan
AG3 — pulpettak i spegelvänd vy
AG4 — riktig körning
AG5 — svit och dokument
AG6 — commits, granskning, spegling

Nyckelord:
AG1: BASLINJE
AG2: piloten för StartKlart
AG3: pulpettak
AG4: e2e_140
AG5: passed
AG6: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/140/rapport.md.
Rapportrad: AG1, AG2, AG3, AG4, AG5, AG6
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
