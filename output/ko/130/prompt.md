Session 130 — Kort granskning ur claude.jsonl, spärr mot ändrade tester, test_server_sh på egen port, sviten mot standardmiljö. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Tillåtna teständringar: tests/test_server_sh.py

Specifikation: /Users/max/StartKlart/output/spec/130_kort_granskning_testspärr.md (6561 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Ingen produktkod (startklart/, static/). Inget test får ändras till ny förväntan, tas bort eller skippas, utom tests/test_server_sh.py enligt X4. Ingen deploy, inga riktiga mejl, inga produktionskommandon. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
X1 — baslinje
X2 — kort granskning
X3 — spärr mot ändrade tester
X4 — test_server_sh på egen port
X5 — standardmiljö för sviten och testdatans namn
X6 — hela sviten och dokumenten
X7 — commits, granskning, spegling

Nyckelord:
X1: BASLINJE
X2: granska_kort
X3: SPARR
X4: 8765
X5: KUNDFLODE
X6: passed
X7: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/130/rapport.md.
Rapportrad: X1, X2, X3, X4, X5, X6, X7
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
