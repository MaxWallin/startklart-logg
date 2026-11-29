Session 127 — Skippade tester, Danderyds situationsplan i guiden, fasadkravet i dokumenten, utredning om egen fasadritning. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/127_skippade_danderyd_guide_fasadutredning.md (6935 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. kundguide_layout.py ändras inte. Kommunernas krav ändras inte. Inget test får ändras så att det förväntar sig något annat, tas bort eller skippas, inte heller tester du själv skriver i sessionen. Ingen deploy, inga riktiga mejl, inga produktionskommandon. Varje fallet kommando redovisas med tid i rapporten. granska.py körs sist av alla kommandon, rapporten efter. OK bara när det prövades. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
U1 — baslinje
U2 — skippade tester
U3 — Danderyds situationsplan i guiden
U4 — fasadkravet i dokumenten
U5 — utredning: kan StartKlart rita en enkel fasadritning
U6 — körning, hela sviten och dokumenten
U7 — commits, granskning, spegling

Nyckelord:
U1: BASLINJE
U2: skipped
U3: Situationsplan
U4: befintlig
U5: fasadritning_utredning
U6: passed
U7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/127/rapport.md.
Rapportrad: U1, U2, U3, U4, U5, U6, U7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
