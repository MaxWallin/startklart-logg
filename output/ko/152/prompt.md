Session 152 — Fasadsteget enligt skissen: bredare layout, läsbar förhandsvisning, reglage, större takformskort, överlapp rättat. Rättning av session 150 (inom Claudes gräns, skissen godkänd av Max 2026-10-14).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/152_fasadsteg_enligt_skiss.md (5665 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara steg 4 i KUNDFLODE=1. Fält till /api/generate/eldstad och PDF:en oförändrade. Gränser ur servern. Ett test återställs till sin ursprungliga rad; inga andra tester ändras, tas bort eller skippas. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats och syns i bilden, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AR1 — baslinje
AR2 — layout
AR3 — läsbar förhandsvisning
AR4 — reglage
AR5 — takformskort och överlapp
AR6 — riktig körning
AR7 — svit, dokument, avslut

Nyckelord:
AR1: BASLINJE
AR2: 1024
AR3: sha256
AR4: range
AR5: elementFromPoint
AR6: e2e_152
AR7: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/152/rapport.md.
Rapportrad: AR1, AR2, AR3, AR4, AR5, AR6, AR7
Sist i rapporten: HEAD lokalt, origin/main och VPS.
