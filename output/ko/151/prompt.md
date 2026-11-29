Session 151 — Kundflödet utan montör: installatörens kontaktuppgifter valfria, guidens texter och rutan Efter startbeskedet. Beslut av Max 2026-10-15 09:00.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/151_kundflode_utan_montor.md (5358 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara KUNDFLODE=1 ändras; montörsflödet oförändrat (visas med diff). Texterna ordagrant ur specen. Befintliga tester ändras inte, tas inte bort, skippas inte. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AQ1 — baslinje
AQ2 — installatören i steg 2
AQ3 — guidens texter
AQ4 — rutan Efter startbeskedet
AQ5 — tester och jämförelse
AQ6 — riktig körning
AQ7 — svit, dokument, avslut

Nyckelord:
AQ1: BASLINJE
AQ2: montor_telefon
AQ3: eget BankID
AQ4: slutbeskedet
AQ5: diff
AQ6: e2e_151
AQ7: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/151/rapport.md.
Rapportrad: AQ1, AQ2, AQ3, AQ4, AQ5, AQ6, AQ7
Sist i rapporten: HEAD lokalt, origin/main och VPS.
