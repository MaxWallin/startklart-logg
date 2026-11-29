Session 176 — Rättning: retry när databasanslutningen är stängd (503 på Handlingar) och tydligare nätverksfel i klienten. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/176_db_retry_generate.md (3611 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
DY — baslinje
DZ — retry och pool
EA — klienten
EB — svit och avslut

Nyckelord:
DY: BASLINJE
DZ: max_idle
EA: Kunde inte nå servern
EB: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/176/rapport.md.
Rapportrad: DY, DZ, EA, EB
Sist i rapporten: HEAD lokalt, origin/main och VPS.
