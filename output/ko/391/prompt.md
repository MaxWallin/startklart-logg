Session 391 — Kartläggning (ingen skrivning till Neon): stosmått för de 68 Contura som saknar rökrörsdiameter. Max 2026-11-04 'fyll i så mycket som möjligt'.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/391_contura_stos_kartlaggning.md (3011 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod och inga tester ändras. Mot Neon bara SELECT. Nätverk bara Conturas egen webbplats (läsning). Ingen testsvit, ingen deploy, inget mot produktionen eller servern, inga mejl. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Egna hjälpskript under output/kartlaggning_391/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JE — kartläggning
JF — avslut

Nyckelord:
JE: KARTLAGGNING
JF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/391/rapport.md.
Rapportrad: JE, JF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
