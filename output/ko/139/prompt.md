Session 139 — Vakt för kön: stoppar hängda körningar och kan startas om via fil, samt keep-awake. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/139_vakt_omstart.md (5435 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git och launchctl. Högst 60 rader per Write eller Edit. Ingen produktkod. Vakten dödar bara claude-processen vars PID står i en PAGAR-fil, aldrig interaktiva fönster, och testas i tmp_path innan den skarpa LaunchAgenten laddas. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AF1 — baslinje
AF2 — vakten
AF3 — tester
AF4 — LaunchAgent
AF5 — keep-awake
AF6 — svit, dokument, commits, granskning

Nyckelord:
AF1: BASLINJE
AF2: OMSTART
AF3: test_ko_vakt
AF4: ai.startklart.vakt
AF5: caffeinate
AF6: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/139/rapport.md.
Rapportrad: AF1, AF2, AF3, AF4, AF5, AF6
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
