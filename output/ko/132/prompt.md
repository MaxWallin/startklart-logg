Session 132 — Fasadritning: taket i långsidan, skorstenen ur takytan, riktiga måttlinjer. Inte inkopplad i flödet. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/132_fasadritning_tak_mattlinjer.md (6580 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Ändringar bara i startklart/generators/fasadritning.py (och fasad_geometri.py), scripts/e2e_131_fasad.py och en ny testfil; inget under startklart/routes/ eller static/, inget ändrat flöde. Inget befintligt test får ändras, tas bort eller skippas, inte heller tests/test_fasadritning_y4.py. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
Z1 — baslinje
Z2 — taket i långsidan
Z3 — skorstenen ur takytan
Z4 — måttlinjer, text och huvud
Z5 — tester
Z6 — riktiga byggnader igen
Z7 — svit, dokument, commits, granskning

Nyckelord:
Z1: BASLINJE
Z2: nocklinje
Z3: takyta_hojd
Z4: decimalkomma
Z5: test_fasadritning_z5
Z6: e2e_132
Z7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/132/rapport.md.
Rapportrad: Z1, Z2, Z3, Z4, Z5, Z6, Z7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
