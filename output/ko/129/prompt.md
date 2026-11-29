Session 129 — Regressionen i test_a7_0115, kvarvarande montörstexter i guiden, Danderyds situationsplan som notis. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/129_test0115_guidetexter_danderyd.md (6040 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. kundguide_layout.py ändras inte. Kommunernas krav ändras inte. Montörsflödet (KUNDFLODE=0) oförändrat. Inget test får ändras, tas bort eller skippas. Rätta koden, inte testet. 'Flakigt' är ingen orsak. Ingen deploy, inga riktiga mejl, inga produktionskommandon. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
W1 — baslinje
W2 — test_a7_0115
W3 — montörstexter i guiden med KUNDFLODE=1
W4 — Danderyds situationsplan som notis
W5 — körning, hela sviten och dokumenten
W6 — commits, granskning, spegling

Nyckelord:
W1: BASLINJE
W2: test_a7_0115
W3: zip-filen
W4: notis
W5: passed
W6: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/129/rapport.md.
Rapportrad: W1, W2, W3, W4, W5, W6
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
