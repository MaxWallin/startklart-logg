Session 155 — Kön: utloggning känns igen, gammalt LAS tas bort, hookens beteckningar (verktyg inom Claudes gräns).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/155_ko_utloggning_las_hook.md (3615 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Befintliga tester ändras inte, tas inte bort, skippas inte. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AU1 — baslinje
AU2 — utloggning
AU3 — gammalt LAS
AU4 — stop-hooken
AU5 — svit, dokument, avslut

Nyckelord:
AU1: BASLINJE
AU2: UTLOGGAD
AU3: ProcessLookupError
AU4: _RE_BETECKNING
AU5: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/155/rapport.md.
Rapportrad: AU1, AU2, AU3, AU4, AU5
Sist i rapporten: HEAD lokalt, origin/main och VPS.
