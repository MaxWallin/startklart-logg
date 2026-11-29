Session 153 — Regression i hela sviten efter 151: test_a7_0115 faller i hela sviten men passerar ensamt. Rättning inom Claudes gräns.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/153_regression_test_a7.md (3110 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Rätta orsaken, inte testet; befintliga tester ändras inte. Ingen omkörning eller rerun-plugin. Flakigt är ingen orsak. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AS1 — baslinje
AS2 — återskapa
AS3 — hitta orsaken
AS4 — rätta
AS5 — dokument och avslut

Nyckelord:
AS1: BASLINJE
AS2: test_a7
AS3: kombination
AS4: passed
AS5: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/153/rapport.md.
Rapportrad: AS1, AS2, AS3, AS4, AS5
Sist i rapporten: HEAD lokalt, origin/main och VPS.
