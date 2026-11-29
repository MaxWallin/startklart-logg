Session 134 — Fasadritning: rättningar i planskissen, och fasadritningen in i paketet via API:t (backend). Ingen frontend. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/134_fasadritning_i_paketet.md (6978 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Ingen ändring i static/. Montörsflödet oförändrat: utan de nya fälten blir allt som i dag. Inget befintligt test får ändras, tas bort eller skippas. Status OK bara när resultatfilen visar det, skrivs exakt 'Status: OK'. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AB1 — baslinje
AB2 — planskissen och textkrock
AB3 — API:t tar emot fälten
AB4 — samma källa överallt
AB5 — riktig körning
AB6 — svit och dokument
AB7 — commits, granskning, spegling

Nyckelord:
AB1: BASLINJE
AB2: 1:200
AB3: takform
AB4: saknade_handlingar
AB5: e2e_134
AB6: passed
AB7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/134/rapport.md.
Rapportrad: AB1, AB2, AB3, AB4, AB5, AB6, AB7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
