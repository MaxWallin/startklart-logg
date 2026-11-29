Session 126 — Fasadkravet ur en funktion, Danderyds situationsplan i zip, källor för 0188/0115, bevakaren och PAGAR utan PID, gallring av output/. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/126_fasadkrav_danderyd_gallring.md (7692 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. kundguide_layout.py ändras inte. Kommunernas krav ändras inte. Ingen deploy, inga riktiga mejl, inga produktionskommandon. Inga mockade svar i det som bevisar T2 och T7. Varje fallet kommando redovisas med tid i rapporten. granska.py körs sist av alla kommandon, rapporten efter. OK bara när det prövades. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
T1 — baslinje
T2 — fasadkravet ur en funktion
T3 — källor för 0188 och 0115
T4 — Danderyds situationsplan i zip
T5 — bevakaren och PAGAR utan PID
T6 — gallring av output/
T7 — körning, hela sviten och dokumenten
T8 — commits, granskning, spegling

Nyckelord:
T1: BASLINJE
T2: fasadritning
T3: lage_kalla
T4: Situationsplan
T5: AVBRUTEN_FEL
T6: gallring_126
T7: passed
T8: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/126/rapport.md.
Rapportrad: T1, T2, T3, T4, T5, T6, T7, T8
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
