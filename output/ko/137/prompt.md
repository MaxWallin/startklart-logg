Session 137 — Fasadritning: gavelvyn spegelvänd, utanpåliggande skorsten på rätt fasad, avklippt text i 390 px. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/137_spegling_utanp_mobiltext.md (5651 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Montörsflödet (KUNDFLODE=0) oförändrat. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'; en skärmbild är bevis först när du öppnat den med Read och beskrivit den. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AE1 — baslinje
AE2 — vänster och höger i båda vyerna
AE3 — utanpåliggande skorsten på rätt fasad
AE4 — text i 390 px
AE5 — riktig körning
AE6 — svit, dokument, commits, granskning

Nyckelord:
AE1: BASLINJE
AE2: betraktarens vänster
AE3: utanpaliggande
AE4: clientWidth
AE5: e2e_137
AE6: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/137/rapport.md.
Rapportrad: AE1, AE2, AE3, AE4, AE5, AE6
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
