Session 172 — Kontroll av fasadsteget i mobil mot produktionen (ingen kodändring i appen, ingen deploy).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/172_kontroll_mobil_prod.md (2474 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Appens kod ändras inte. Inga påhittade mått. Ingen deploy, inga mejl, inga kommandon mot servern (bara webbläsare/GET mot produktionssidan), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
DQ — mobilkontroll mot produktionen
DR — avslut

Nyckelord:
DQ: naturalWidth
DR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/172/rapport.md.
Rapportrad: DQ, DR
Sist i rapporten: HEAD lokalt, origin/main och VPS.
