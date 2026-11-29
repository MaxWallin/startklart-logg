Session 405 — Kartläggning: kontrollplan eldstad, skorstenshöjd (NVI 3000), regelregister. Bara läsning, ingen kodändring.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/405_kartlagg_regler_kontrollplan_skorsten.md (4459 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod, inga tester och inga data ändras; bara output/spec/405_kartlaggning_resultat.md, STATUS.md och docs. Inga tester utom test_docs_storlek. Inget mot servern, mot Neon bara SELECT, inga mejl. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Gissa aldrig paragrafinnehåll. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga på main, avsluta utan frågor. Klart senast 16:30 svensk tid.

Beteckningar:
LA — kontrollplanen
LB — skorstenshöjden
LC — regelregister och avslut

Nyckelord:
LA: BASLINJE
LB: NVI
LC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/405/rapport.md.
Rapportrad: LA, LB, LC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
