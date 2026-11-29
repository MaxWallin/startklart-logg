Session 135 — Fasadritning i steg 2 för kunden: bildkort för takform och tre mått. Bara KUNDFLODE=1. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/135_fasadfalt_steg2.md (6236 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Montörsflödet (KUNDFLODE=0) oförändrat. Bilderna kopieras med cp, ritas inte om. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AC1 — baslinje
AC2 — kommunnamnet i huvudet
AC3 — riktiga formulärfält
AC4 — steg 2 i kundflödet
AC5 — tester
AC6 — riktig körning i webbläsaren
AC7 — svit, dokument, commits, granskning

Nyckelord:
AC1: BASLINJE
AC2: Täby kommun
AC3: test_frontend_kontrakt
AC4: Sadeltak
AC5: aria-pressed
AC6: steg2_390
AC7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/135/rapport.md.
Rapportrad: AC1, AC2, AC3, AC4, AC5, AC6, AC7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
