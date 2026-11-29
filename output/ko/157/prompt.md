Session 157 — Kön: utloggningskontrollen får bara läsa claude-processens egna fel, inte testutdata (rättning av 155, inom Claudes gräns).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/157_utloggning_bara_egna_fel.md (2666 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara scripts/ko/bevakare.py och nya tester. Befintliga tester ändras inte, tas inte bort, skippas inte. Inga mejl, ingen deploy. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AW1 — baslinje
AW2 — rättning
AW3 — svit, dokument, avslut

Nyckelord:
AW1: BASLINJE
AW2: tool_result
AW3: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/157/rapport.md.
Rapportrad: AW1, AW2, AW3
Sist i rapporten: HEAD lokalt, origin/main och VPS.
