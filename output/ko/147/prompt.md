Session 147 — Radbrytning i fastighetstypens kort på mobil. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/147_radbrytning_fastighetstyp.md (2206 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Bara main.css och index.html; texterna i korten ändras inte. Inget befintligt test får ändras, tas bort eller skippas. Ingenting raderas med rm. Status OK bara när resultatet visar det, skrivs exakt 'Status: OK'; en skärmbild är bevis först när du öppnat den med Read och beskrivit den. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AM1 — baslinje
AM2 — rättning
AM3 — prov, svit, dokument, avslut

Nyckelord:
AM1: BASLINJE
AM2: Flerbostadshus
AM3: passed

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/147/rapport.md.
Rapportrad: AM1, AM2, AM3
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS på 7b1c907, kontrolleras inte).
