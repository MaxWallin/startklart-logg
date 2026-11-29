Session 228 — Rivningsflödet: avgiftstexten, "rr" och "skälläge". Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/rivning_texter_228.md (3725 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras utom enligt raden Tillatna testandringar.
Tillatna testandringar: tester vars förväntade text innehåller den gamla avgiftstexten eller "rr" (byt till den nya texten); varje ändrad rad listas i rapporten
 Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning. ScheduleWakeup får aldrig användas; sviten i en process med run_in_background och Monitor. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
MC — baslinje
MD — avgiftstexten
ME — rivningsplanens ord
MF — avslut

Nyckelord:
MC: BASLINJE
MD: taxa
ME: rivningsplan
MF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/228/rapport.md.
Rapportrad: MC, MD, ME, MF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
