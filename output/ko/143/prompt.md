Session 143 — Deploy-väg i kön med GODKAND-fil låst till prompten. Ingen deploy i denna session. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/143_deploy_vag_i_kon.md (4386 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Produkten ändras inte. Inget befintligt test får ändras, tas bort eller skippas. Du skriver aldrig en fil som heter DEPLOY_GODKAND utanför tmp_path. Ingenting raderas med rm. Status OK bara när resultatet visar det, skrivs exakt 'Status: OK'. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AJ1 — baslinje
AJ2 — godkännande i bevakaren
AJ3 — spärr i hooken
AJ4 — tester
AJ5 — dokument
AJ6 — avslut

Nyckelord:
AJ1: BASLINJE
AJ2: _deploy_godkand
AJ3: sparra_kommando
AJ4: passed
AJ5: COMMITS
AJ6: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/143/rapport.md.
Rapportrad: AJ1, AJ2, AJ3, AJ4, AJ5, AJ6
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS på d2854f9, kontrolleras inte).
