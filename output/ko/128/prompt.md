Session 128 — Testfiler till tests/fixtures, SKIPPADE på sista hela sviten, Danderyds guidetext, pilotklart enligt fasadbeslutet, texterna till 'du' i kundflödet. Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/128_testfiler_danderyd_dutexter.md (7952 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. kundguide_layout.py ändras inte. Kommunernas krav ändras inte. Montörsflödet (KUNDFLODE=0) oförändrat. Inget test får ändras så att det förväntar sig något annat, utom det V5 och V6 f räknar upp. Ingen deploy, inga riktiga mejl, inga produktionskommandon. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
V1 — baslinje
V2 — testfilerna
V3 — SKIPPADE på sista hela sviten
V4 — Danderyds guidetext
V5 — pilotklart enligt fasadbeslutet
V6 — texterna till 'du' med KUNDFLODE=1
V7 — körning, hela sviten och dokumenten
V8 — commits, granskning, spegling

Nyckelord:
V1: BASLINJE
V2: fixtures
V3: SKIPPADE
V4: e-tjänst
V5: befintlig
V6: texter
V7: passed
V8: origin

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/128/rapport.md.
Rapportrad: V1, V2, V3, V4, V5, V6, V7, V8
Sist i rapporten: HEAD lokalt, origin/main och VPS (VPS oförändrad på e0afc27, kontrolleras inte).
