Session 124 — Nytt flöde under piloten, del 1: KUNDFLODE, sista sidan, fälten i steg 2, Fallkrav. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/124_kundflode_falt.md (7282 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Högst 60 rader per Write eller Edit. kundguide_layout.py ändras inte. Fält döljs, tas inte bort. Ingen deploy, inga riktiga mejl, inga produktionskommandon. Inga mockade svar i det som bevisar R5 och R6. Varje fallet kommando redovisas med tid i rapporten. OK bara när det prövades. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
R1 — baslinje och PROJ_DATA
R2 — Fallkrav i Stop-hooken
R3 — inställningen KUNDFLODE
R4 — fälten i steg 2
R5 — körning mot lokal server, alla fem kommuner
R6 — uppladdning mot riktig server
R7 — hela sviten och dokumenten
R8 — commits, granskning, spegling, städning

Nyckelord:
R1: BASLINJE
R2: Fallkrav
R3: KUNDFLODE
R4: Tilluftsintag
R5: falt_steg2
R6: zip
R7: passed
R8: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md. Skriv rapporten även till output/korningar/124/rapport.md.
Rapportrad: R1, R2, R3, R4, R5, R6, R7, R8
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
