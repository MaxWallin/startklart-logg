Session 183 — Rätta rubriken för session 182 i STATUS.md (docs). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/183_status_rubrik_182.md (1345 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara rubrikraden i STATUS.md ändras. Ingen kod och inga tester ändras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
FE — rättningen
FF — avslut

Nyckelord:
FE: test_docs_storlek
FF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/183/rapport.md.
Rapportrad: FE, FF
Sist i rapporten: HEAD lokalt och origin/main.
