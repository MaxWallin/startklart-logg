Session 159 — Kontroll i fem kommuner efter deploy 158: e2e_prod.py följer kundflödets fem steg, utredning av fasadsteget vid befintlig skorsten.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/159_e2e_prod_fem_steg.md (3771 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara scripts/e2e_prod.py och dokumenten ändras. Ingen deploy, inga kommandon mot servern. Mot produktionssidan bara GET och e2e_prod.py utan skickflagga. Inga mejl. Hemligheter skrivs aldrig ut. Inget test ändras, tas bort eller skippas. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
BD — e2e_prod.py följer fem steg
BE — kontroll i fem kommuner mot produktionen
BF — fasadsteget vid befintlig skorsten
BG — avslut

Nyckelord:
BD: doc-item
BE: e2e_prod_159
BF: fasad_rokkanal_typer
BG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/159/rapport.md.
Rapportrad: BD, BE, BF, BG
Sist i rapporten: HEAD lokalt, origin/main och VPS.
